# Topología física y enlaces troncales

## 1. Objetivo

Este documento define la distribución física de los principales elementos de red y las VLAN que deberán transportarse por los enlaces troncales de la arquitectura propuesta.

El diseño utiliza un switch principal en el CPD y tres switches de acceso, uno por planta. El FortiGate actuará como puerta de enlace de las VLAN y como punto central de control de las comunicaciones entre segmentos.

## 2. Topología general

```text
                         INTERNET
                            |
                       Router / ONT
                            |
                        FORTIGATE
                            |
                       trunk 802.1Q
                            |
                         SW-CPD
                    /        |        \
               trunk       trunk       trunk
                 |           |           |
               SW-PB       SW-P1       SW-P2
             Planta baja   Planta 1    Planta 2
```

El CPD se encuentra en la planta segunda, próximo al área de Informática. En él se ubican el router/ONT, el FortiGate, SW-CPD y el servidor físico utilizado para alojar los servicios virtualizados.

## 3. Distribución por switches

### SW-CPD

Switch principal de distribución situado en el CPD.

Conexiones principales:
- FortiGate mediante trunk 802.1Q.
- SW-PB mediante trunk 802.1Q.
- SW-P1 mediante trunk 802.1Q.
- SW-P2 mediante trunk 802.1Q.
- Host físico de virtualización.
- SRV-DC01 y SRV-FS01 se conectarán lógicamente a VLAN 50 - SERVIDORES a través del host.

### SW-PB

Da servicio a:
- Puestos de Registro, Tributos/Recaudación y atención al ciudadano: VLAN 10 - PLANTA_BAJA.
- Puestos de Policía Local: VLAN 40 - POLICIA.
- Impresora general, impresora pequeña de Registro e impresora de Policía: VLAN 60 - IMPRESORAS.
- AP-01 y AP-04.

### SW-P1

Da servicio a:
- Puestos de Secretaría/Alcaldía, Intervención/Tesorería y Recursos Humanos: VLAN 20 - PLANTA_1.
- Impresora general: VLAN 60 - IMPRESORAS.
- AP-02.

### SW-P2

Da servicio a:
- Puestos de Urbanismo e Informática: VLAN 30 - PLANTA_2.
- Impresora general: VLAN 60 - IMPRESORAS.
- AP-03.

## 4. VLAN permitidas en los trunks

No se transportarán todas las VLAN por todos los enlaces de acceso. Cada trunk transportará únicamente las VLAN necesarias en el switch de destino.

| Enlace | VLAN transportadas |
| --- | --- |
| FortiGate ↔ SW-CPD | 10, 20, 30, 40, 50, 60, 70, 80, 90 |
| SW-CPD ↔ SW-PB | 10, 40, 60, 70, 80, 90 |
| SW-CPD ↔ SW-P1 | 20, 60, 70, 80, 90 |
| SW-CPD ↔ SW-P2 | 30, 60, 70, 80, 90 |

La VLAN 50 - SERVIDORES permanece en el entorno del CPD y no necesita transportarse hacia los switches de acceso mientras no exista ningún servidor conectado físicamente a ellos.

## 5. Conexión de los puntos de acceso

Los puntos de acceso deberán permitir transportar más de una VLAN. Su interfaz de gestión pertenecerá a VLAN 70 - GESTION y los SSID se asociarán a:

- VLAN 80 - WIFI_CORP.
- VLAN 90 - WIFI_INVITADOS.

Por tanto, los puertos de switch utilizados por los AP deberán configurarse para transportar estas VLAN de acuerdo con las capacidades y sintaxis del equipamiento utilizado.

## 6. Puertos de acceso

Los puestos cableados y las impresoras utilizarán puertos de acceso asociados a una única VLAN.

| Tipo de dispositivo | VLAN |
| --- | ---: |
| Puestos planta baja | 10 |
| Puestos planta primera | 20 |
| Puestos planta segunda | 30 |
| Puestos Policía Local | 40 |
| Servidores virtualizados | 50 |
| Impresoras | 60 |
| Gestión de infraestructura | 70 |

Los equipos de Informática continuarán perteneciendo a VLAN 30 - PLANTA_2. Sus privilegios de administración se establecerán mediante políticas específicas del FortiGate basadas en sus direcciones IP y no mediante una VLAN adicional.

## 7. Criterio de diseño

La topología diferencia la distribución física de la segmentación lógica. Por ejemplo, SW-PB conecta simultáneamente puestos de planta baja, Policía, impresoras y puntos de acceso, pero cada tipo de dispositivo pertenece a la VLAN correspondiente.

Los enlaces troncales permiten extender estas VLAN hasta SW-CPD y el FortiGate. El firewall será el responsable de aplicar la matriz de comunicaciones definida para determinar qué tráfico puede pasar entre los diferentes segmentos.

Esta distribución será la referencia para la posterior implementación del laboratorio y para documentar las configuraciones de switching y firewall.
