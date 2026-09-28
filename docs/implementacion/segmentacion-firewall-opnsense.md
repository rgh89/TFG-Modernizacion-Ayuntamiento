# Implementación del firewall OPNsense y segmentación 802.1Q

## Objetivo

Este documento describe la implementación práctica del núcleo de segmentación del laboratorio: el switch AOS-CX, el enlace troncal 802.1Q y OPNsense como firewall y punto de control inter-VLAN.

El propósito no es únicamente registrar comandos o pantallas. Se documenta el funcionamiento de cada elemento para que la memoria pueda explicar por qué la segmentación funciona, cómo se transportan las VLAN y en qué punto se aplican las políticas de seguridad.

## Arquitectura del laboratorio

El camino de datos validado es:

```text
Equipo final
    |
Puerto access del SW-CPD
    |
VLAN correspondiente
    |
SW-CPD (AOS-CX)
    |
Puerto trunk 802.1Q
    |
TFG-TRUNK (VMware LAN Segment)
    |
em2 de OPNsense
    |
Subinterfaz VLAN
    |
Reglas de firewall
```

OPNsense dispone actualmente de:

| Interfaz | Función | Dirección |
|---|---|---|
| em0 | WAN mediante VMnet8 | DHCP, red 172.16.250.0/24 |
| em1 | Administración temporal mediante VMnet1 | 192.168.29.2/24 |
| em2 | Interfaz física padre del trunk 802.1Q | Sin dirección IP |
| vlan01 sobre em2, tag 70 | GESTION | 192.168.70.1/24 |

La administración temporal mediante 192.168.29.0/24 es auxiliar del laboratorio y no forma parte de la arquitectura municipal definitiva.

## Puertos identificados en SW-CPD

Durante el montaje se verificó la correspondencia real entre los adaptadores virtuales de VMware y las interfaces del simulador AOS-CX, evitando asumir que su numeración era idéntica.

La disposición utilizada queda:

| Interfaz AOS-CX | Función |
|---|---|
| 1/1/1 | Acceso para PC-IT / VLAN30 |
| 1/1/2 | Gestión temporal del laboratorio / VLAN29 |
| 1/1/3 | Trunk hacia OPNsense |

El puerto 1/1/3 se configura como enlace troncal. Las VLAN corporativas se transportan etiquetadas mediante IEEE 802.1Q.

## Puertos access y trunk

Un puerto **access** conecta normalmente un dispositivo final. El equipo final no necesita conocer el identificador de VLAN: el switch asocia las tramas recibidas sin etiqueta a la VLAN configurada en ese puerto.

Un puerto **trunk** transporta varias VLAN por un mismo enlace. Para distinguirlas, las tramas se etiquetan con el identificador 802.1Q correspondiente. En este laboratorio el trunk permite que OPNsense reciba múltiples redes lógicas utilizando una única interfaz física virtual, em2.

Por ejemplo, para VLAN30:

```text
PC-IT
  |
1/1/1  ACCESS VLAN30 (tráfico sin etiqueta hacia el PC)
  |
SW-CPD
  |
1/1/3  TRUNK (VLAN30 etiquetada)
  |
TFG-TRUNK
  |
OPNsense em2
  |
VLAN30 sobre em2
```

## Validación inicial con VLAN70 GESTION

La primera VLAN validada de extremo a extremo ha sido VLAN70, destinada a gestión.

Direccionamiento utilizado:

- Red: 192.168.70.0/24.
- OPNsense/Gateway: 192.168.70.1.
- SW-CPD: 192.168.70.10.
- VLAN ID: 70.
- Interfaz padre en OPNsense: em2.
- Puerto trunk en SW-CPD: 1/1/3.

En AOS-CX, VLAN70 se transporta etiquetada por el trunk. En OPNsense se creó una subinterfaz VLAN sobre em2 con tag 70 y se asignó como interfaz GESTION.

## Comprobación de capa 2 y etiquetado

Antes de analizar las reglas del firewall se comprobó que el enlace físico virtual estaba activo. La interfaz em2 de OPNsense mostró enlace activo a 1 Gb/s full-duplex.

Para verificar el etiquetado se realizó una captura directamente sobre la interfaz padre:

```text
tcpdump -eni em2 vlan 70
```

Durante un ping desde SW-CPD (192.168.70.10) hacia OPNsense (192.168.70.1), la captura mostró tramas con:

- EtherType 802.1Q.
- VLAN ID 70.
- IPv4.
- ICMP echo request.
- Origen 192.168.70.10.
- Destino 192.168.70.1.

Esta comprobación permite separar dos conceptos importantes: **el transporte correcto de la VLAN** y **la autorización del tráfico por el firewall**. Que una trama alcance la interfaz de OPNsense no significa que deba ser aceptada.

## Funcionamiento de las reglas de OPNsense

OPNsense actúa como firewall stateful. Las interfaces VLAN representan las diferentes zonas o segmentos de seguridad y las reglas determinan qué tráfico puede entrar por cada una de ellas.

La política del proyecto sigue el principio de **denegación por defecto y autorización explícita**. Por ello, la mera creación de una interfaz VLAN y de su dirección IP no autoriza automáticamente las comunicaciones.

Durante la validación de VLAN70 se observó que las solicitudes ICMP llegaban correctamente a em2, pero no obtenían respuesta. La captura de paquetes permitió demostrar que el trunk y el etiquetado eran correctos. La causa era la ausencia de una regla de entrada que autorizase ese tráfico en GESTION.

Se añadió una regla inicial de validación:

| Parámetro | Valor |
|---|---|
| Acción | Pass |
| Interfaz | GESTION |
| Dirección | In |
| IP | IPv4 |
| Protocolo | ICMP |
| Origen | GESTION net |
| Destino | This Firewall |
| Descripción | Regla temporal de validación ICMP |

Tras aplicar la regla, el firewall respondió a los paquetes ICMP. Con ello quedó validado el recorrido completo de VLAN70 desde el switch hasta OPNsense.

Esta regla es de validación y no sustituye a la política definitiva. Las reglas finales se derivarán de la matriz de comunicaciones del proyecto y se limitarán a los orígenes, destinos, protocolos y servicios estrictamente necesarios.

## Metodología de diagnóstico utilizada

La validación se realiza por capas para evitar modificar configuraciones sin conocer el origen del problema:

1. Comprobar estado de las interfaces.
2. Comprobar pertenencia de puertos a las VLAN.
3. Verificar access frente a trunk.
4. Consultar la tabla MAC del switch.
5. Probar conectividad con ICMP.
6. Capturar tráfico en la interfaz física del firewall.
7. Comprobar que la etiqueta 802.1Q esperada llega al firewall.
8. Revisar las reglas únicamente después de demostrar que la capa 2 funciona.

Este procedimiento resulta reproducible para las VLAN restantes.

## VLAN30 PLANTA_2

La siguiente red incorporada es VLAN30, correspondiente a PLANTA_2 y donde se ubican Urbanismo e Informática.

En SW-CPD se ha creado VLAN30 y se ha configurado:

- 1/1/1 como puerto access/untagged VLAN30 para PC-IT.
- 1/1/3 como puerto trunk/tagged para VLAN30 hacia OPNsense.
- VLAN30 en estado operativo UP.

Direccionamiento previsto:

- Red: 192.168.30.0/24.
- Gateway OPNsense: 192.168.30.1.
- PC-IT-01: 192.168.30.10.
- PC-IT-02: 192.168.30.11.

El siguiente paso es crear VLAN30 sobre em2 en OPNsense, asignarla como interfaz, configurar 192.168.30.1/24 y validar el camino PC-IT -> SW-CPD -> trunk -> OPNsense.

## Criterio para la memoria del TFG

La memoria no reproducirá todas las incidencias operativas del montaje. Se recogerán las decisiones, configuración final, metodología de diagnóstico y pruebas que aporten valor técnico.

La validación de VLAN70 sí resulta especialmente útil como ejemplo experimental porque demuestra:

- funcionamiento de un trunk 802.1Q;
- diferencia entre interfaz física y subinterfaz VLAN;
- separación entre conectividad de capa 2 y política de firewall;
- comportamiento de la denegación implícita;
- utilidad de la captura de paquetes para localizar el punto de bloqueo;
- aplicación de permisos explícitos y verificables.

Cuando se implemente la matriz definitiva, cada regla relevante se documentará indicando acción, interfaz, origen, destino, protocolo/puerto, justificación funcional y prueba P01-P19 asociada.
