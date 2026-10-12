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
TRUNK-FW-SWCPD (VMware LAN Segment)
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
TRUNK-FW-SWCPD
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


## Explicación didáctica del recorrido de un paquete

Uno de los objetivos complementarios de este TFG es utilizar la implementación práctica para profundizar en redes y comprender con mayor detalle qué ocurre con el tráfico en cada punto de la infraestructura. Por ello, además de demostrar que la solución funciona, se documenta el recorrido de los paquetes y la función de cada elemento.

### 1. Del equipo final al switch

Un equipo conectado a un puerto access transmite tráfico Ethernet ordinario sin necesidad de etiquetar la VLAN. Es el switch quien asocia ese puerto a una VLAN determinada.

Por ejemplo, PC-IT se conecta a un puerto access de VLAN30. Desde el punto de vista del PC, utiliza simplemente su dirección IP, máscara, gateway y DNS. La pertenencia a VLAN30 la determina la configuración del puerto del switch.

### 2. Del switch al trunk

Cuando el tráfico debe atravesar el enlace entre SW-CPD y OPNsense, el switch necesita transportar varias VLAN por el mismo enlace. Para distinguirlas utiliza IEEE 802.1Q.

Conceptualmente:

```text
Trama en puerto access
[Ethernet][IP][Datos]

        ↓ SW-CPD

Trama por el trunk
[Ethernet][802.1Q VLAN ID][IP][Datos]
```

De este modo, un único enlace puede transportar VLAN10, VLAN20, VLAN30, VLAN40, VLAN50, VLAN60, VLAN70, VLAN80 y VLAN90 manteniendo la separación lógica.

### 3. Recepción en OPNsense

La interfaz `em2` funciona como interfaz física padre del trunk. No representa por sí misma una red municipal concreta ni necesita una dirección IP para cada segmento.

Sobre ella se crean interfaces VLAN. Por ejemplo:

```text
em2
 ├── VLAN30 -> 192.168.30.1/24
 ├── VLAN50 -> 192.168.50.1/24
 ├── VLAN70 -> 192.168.70.1/24
 └── ...
```

Cuando OPNsense recibe una trama con tag 70 sabe que pertenece a GESTION; cuando recibe una con tag 30, la entrega a la interfaz correspondiente a PLANTA_2.

### 4. Llegar al firewall no equivale a estar autorizado

La validación de VLAN70 permitió comprobar esta diferencia de forma práctica.

Desde SW-CPD (`192.168.70.10`) se generó un ping hacia OPNsense (`192.168.70.1`). Inicialmente no se obtuvo respuesta.

Para determinar el punto del recorrido en el que se encontraba el problema se capturó tráfico en la interfaz física:

```text
tcpdump -eni em2 vlan 70
```

La captura mostró tráfico IEEE 802.1Q con VLAN ID 70 y solicitudes ICMP desde `192.168.70.10` hacia `192.168.70.1`.

Esto permitió concluir que el switch, el enlace trunk, VMware y el etiquetado 802.1Q estaban transportando correctamente el tráfico hasta OPNsense.

El siguiente punto a comprobar era, por tanto, la política del firewall.

### 5. Regla de firewall

La interfaz GESTION no disponía inicialmente de una regla que autorizase ICMP hacia el propio firewall. OPNsense recibió los paquetes, pero su política de filtrado no los autorizaba.

Se creó una regla de validación:

```text
Action:       Pass
Interface:    GESTION
Direction:    in
Protocol:     ICMP
Source:       GESTION net
Destination: This Firewall
```

Después de aplicarla, OPNsense respondió al ping.

La secuencia observada puede resumirse así:

```text
SW-CPD 192.168.70.10
        |
        | ICMP
        v
VLAN70 -> 802.1Q tag 70
        |
        v
1/1/3 -> TRUNK-FW-SWCPD -> em2
        |
        v
Interfaz GESTION
        |
        v
¿Existe una regla que permita el tráfico?
        |
       Sí
        |
        v
192.168.70.1 responde
```

### 6. Firewall stateful

OPNsense es un firewall con seguimiento de estado. Cuando una regla permite iniciar una comunicación, el firewall mantiene información sobre el estado de esa conexión y reconoce el tráfico de respuesta asociado. Esto evita interpretar cada paquete de ida y vuelta como una comunicación completamente independiente.

Las reglas definitivas se diseñarán de acuerdo con la matriz de comunicaciones y con el principio de mínimo privilegio.

### 7. Método mental para diagnosticar la red

La experiencia del laboratorio permite adoptar un método de análisis por capas:

```text
Equipo
  ↓
Puerto access
  ↓
VLAN
  ↓
Switch
  ↓
Trunk 802.1Q
  ↓
Interfaz física OPNsense
  ↓
Interfaz VLAN
  ↓
Regla de firewall
  ↓
Destino
```

Ante un fallo, la pregunta no debe ser únicamente «¿por qué no funciona?», sino «¿hasta qué punto del recorrido está llegando el paquete?».

Las tablas MAC, el estado de interfaces, ping y las capturas de paquetes permiten responder progresivamente a esa pregunta y localizar el nivel en el que se produce el bloqueo.

## Valor formativo del desarrollo práctico

Además del objetivo principal de diseñar y validar una arquitectura de red municipal segmentada y segura, el desarrollo del TFG tiene un valor formativo relevante: permite profundizar de forma aplicada en conceptos de redes que, estudiados únicamente de manera teórica, pueden resultar abstractos.

La construcción progresiva del laboratorio obliga a relacionar conceptos de distintas capas: direccionamiento IPv4, switching, VLAN, puertos access y trunk, etiquetado IEEE 802.1Q, tablas MAC, routing inter-VLAN, interfaces físicas y lógicas, políticas de firewall, seguimiento de estado y análisis de tráfico.

Este enfoque convierte el laboratorio en un entorno de aprendizaje y experimentación controlada. La resolución de incidencias no se plantea como una sucesión de cambios de configuración, sino como un proceso de diagnóstico basado en observar el recorrido real del tráfico, formular una hipótesis, comprobarla y validar el resultado.

Para la memoria académica, este componente formativo puede reflejarse como una consecuencia del enfoque experimental y del proceso de implementación, sin sustituir el objetivo técnico principal del TFG.


## Actualización de implementación — 29/09/2026

La validación posterior corrigió el mapeo inicialmente documentado de las interfaces del simulador AOS-CX. La primera vNIC de VMware corresponde a la interfaz dedicada `mgmt`, no al puerto frontal `1/1/1`. El mapeo comprobado mediante tráfico y tablas MAC es:

- VMware Adapter 1 -> `mgmt` -> VMnet1 (gestión OOB temporal).
- VMware Adapter 2 -> `1/1/1` -> trunk `TRUNK-FW-SWCPD` hacia OPNsense.
- VMware Adapter 3 -> `1/1/2` -> access VLAN30.
- VMware Adapter 4 -> `1/1/3` -> access VLAN80 durante la validación WIFI_CORP.

Por tanto, las referencias anteriores de este documento a `1/1/3` como trunk y `1/1/1` como access VLAN30 corresponden a una fase de diagnóstico anterior y quedan sustituidas por este mapeo validado.

VLAN30 se validó de extremo a extremo. La SVI temporal `192.168.30.2` del switch se retiró una vez terminadas las pruebas; el gateway definitivo es OPNsense `192.168.30.1`.

También se validó VLAN80 WIFI_CORP. El puerto `1/1/3` se convirtió de trunk residual a access VLAN80. La GUI no había retirado inicialmente la configuración trunk antigua, circunstancia detectada porque la MAC del cliente aparecía en VLAN70. Tras comprobar la running-config y corregir el puerto, la MAC se aprendió en VLAN80 y Kea DHCP asignó al cliente `192.168.80.50`.

El detalle cronológico, las reglas y el punto de continuación se mantienen en:
- `docs/implementacion/estado-laboratorio-2026-09-29.md`
- `docs/implementacion/reglas-firewall-plan.md`
- `docs/PLANIFICACION-LABORATORIO.md`
