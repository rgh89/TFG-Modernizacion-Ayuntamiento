# Topología física y enlaces troncales

## 1. Objetivo

Este documento define la distribución física de los principales elementos de red y las VLAN que deberán transportarse por los enlaces troncales de la arquitectura propuesta. La solución parte de una sede que ya dispone de cableado estructurado y armarios de comunicaciones, por lo que la actuación se centra en la sustitución de los switches y puntos de acceso existentes y en la reorganización lógica de la red, no en un recableado integral del edificio.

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

## 3. Dimensionamiento de los switches

| Switch | Ubicación | Capacidad propuesta | Función principal |
| --- | --- | --- | --- |
| SW-CPD | CPD - Planta 2 | 24 puertos | Distribución, servidores y enlaces troncales |
| SW-PB | Planta baja | 48 puertos PoE | Puestos de planta baja y Policía, tres impresoras y dos AP |
| SW-P1 | Planta 1 | 24 puertos PoE | Puestos de planta, una impresora y un AP |
| SW-P2 | Planta 2 | 24 puertos PoE | Urbanismo, Informática, una impresora y un AP |

Los switches de acceso dispondrán de capacidad PoE para alimentar directamente los nuevos puntos de acceso inalámbricos. Los AP existentes, con capacidades de configuración limitadas, serán sustituidos por equipos gestionables capaces de asociar los SSID corporativo y de invitados a sus VLAN correspondientes. SW-PB se dimensiona con 48 puertos debido a que concentra el mayor número de puestos y dispositivos de la sede, incluyendo la zona de Policía Local.

Los enlaces verticales entre el CPD y los armarios de planta se consideran parte de la infraestructura física existente. Siempre que los tendidos existentes sean compatibles con la solución, se reutilizarán y se equiparán con los módulos SFP/SFP+ necesarios para los nuevos switches. En el diseño se representarán como enlaces de fibra óptica entre SW-CPD y los switches de acceso.

En el laboratorio virtual estos enlaces se reproducirán funcionalmente como trunks IEEE 802.1Q, sin que sea necesario simular el medio físico.

## 4. Distribución por switches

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

## 5. VLAN permitidas en los trunks

No se transportarán todas las VLAN por todos los enlaces de acceso. Cada trunk transportará únicamente las VLAN necesarias en el switch de destino.

| Enlace | VLAN transportadas |
| --- | --- |
| FortiGate ↔ SW-CPD | 10, 20, 30, 40, 50, 60, 70, 80, 90 |
| SW-CPD ↔ SW-PB | 10, 40, 60, 70, 80, 90 |
| SW-CPD ↔ SW-P1 | 20, 60, 70, 80, 90 |
| SW-CPD ↔ SW-P2 | 30, 60, 70, 80, 90 |

La VLAN 50 - SERVIDORES permanece en el entorno del CPD y no necesita transportarse hacia los switches de acceso mientras no exista ningún servidor conectado físicamente a ellos.

## 6. Conexión de los puntos de acceso

Los puntos de acceso deberán permitir transportar más de una VLAN. Su interfaz de gestión pertenecerá a VLAN 70 - GESTION y los SSID se asociarán a:

- VLAN 80 - WIFI_CORP.
- VLAN 90 - WIFI_INVITADOS.

Por tanto, los puertos de switch utilizados por los AP deberán configurarse para transportar estas VLAN de acuerdo con las capacidades y sintaxis del equipamiento utilizado.

## 7. Puertos de acceso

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

## 8. Criterio de organización de puertos

Como criterio general, los últimos puertos de los switches se reservarán para infraestructura. Los enlaces troncales o uplinks ocuparán los últimos puertos o interfaces SFP/SFP+ disponibles, mientras que los puertos inmediatamente anteriores se destinarán preferentemente a puntos de acceso e impresoras. Los primeros puertos quedarán destinados principalmente a puestos de usuario.

En SW-PB, por ser el switch con mayor densidad de dispositivos, se toma como referencia inicial la siguiente distribución:

| Puertos / interfaces | Uso previsto |
| --- | --- |
| 1-40 | Puestos de usuario de planta baja y Policía Local |
| 41-43 | Impresoras |
| 44-45 | AP-01 y AP-04 |
| 46 | Reserva |
| 47-48 | Reserva para infraestructura / expansión |
| SFP/SFP+ | Uplink troncal hacia SW-CPD |

La asignación exacta de puertos de usuario podrá ajustarse durante la implementación en función del número de equipos representados. En SW-P1 y SW-P2 se seguirá el mismo criterio de ordenación, reservando las interfaces finales para infraestructura y manteniendo capacidad libre para futuras ampliaciones.

## 9. Criterio de diseño

La topología diferencia la distribución física de la segmentación lógica. Por ejemplo, SW-PB conecta simultáneamente puestos de planta baja, Policía, impresoras y puntos de acceso, pero cada tipo de dispositivo pertenece a la VLAN correspondiente.

Los enlaces troncales permiten extender estas VLAN hasta SW-CPD y el FortiGate. El firewall será el responsable de aplicar la matriz de comunicaciones definida para determinar qué tráfico puede pasar entre los diferentes segmentos.

Esta distribución será la referencia para la posterior implementación del laboratorio y para documentar las configuraciones de switching y firewall.


## Equipamiento seleccionado

Para mantener una solución homogénea y proporcionada al tamaño de la sede, se selecciona la gama **HPE Networking Instant On** para la electrónica de acceso.

### Switching

- **SW-CPD:** HPE Networking Instant On 1960 **JL806A**, 24 puertos Gigabit, 2 puertos 10GBASE-T y 2 SFP+.
- **SW-PB:** HPE Networking Instant On 1960 **JL809A**, 48 puertos Gigabit PoE, 2 puertos 10GBASE-T y 2 SFP+.
- **SW-P1:** HPE Networking Instant On 1960 **JL807A**, 24 puertos Gigabit PoE, 2 puertos 10GBASE-T y 2 SFP+.
- **SW-P2:** HPE Networking Instant On 1960 **JL807A**, 24 puertos Gigabit PoE, 2 puertos 10GBASE-T y 2 SFP+.

### Red inalámbrica

Se seleccionan **cuatro HPE Networking Instant On AP22**, puntos de acceso interiores Wi-Fi 6. La distribución prevista es:

- AP-01: planta baja.
- AP-02: planta 1.
- AP-03: planta 2.
- AP-04: zona de Policía Local.

Los AP se alimentarán mediante PoE desde los switches de acceso. Se configurarán, como mínimo, una red inalámbrica corporativa asociada a la VLAN 80 y una red de invitados asociada a la VLAN 90. La administración de la infraestructura se mantendrá separada mediante la VLAN 70.

La elección de una misma familia para switching y Wi-Fi simplifica la administración de la infraestructura sin trasladar al switching la función de control entre VLAN, que permanecerá centralizada en el firewall.


### Firewall

Como elemento central de seguridad y encaminamiento entre VLAN se selecciona un **Fortinet FortiGate 120G**. El equipo actuará como gateway de las redes definidas, realizará el routing inter-VLAN y aplicará las políticas de comunicación establecidas en la matriz del proyecto.

La elección del 120G proporciona capacidad superior a las necesidades inmediatas de la sede, pero permite mantener margen para el crecimiento de la infraestructura y para futuras actuaciones de seguridad. En el alcance actual se utilizarán únicamente las funciones necesarias para la segmentación, control de acceso, salida a Internet, servicios DHCP previstos y registro de eventos requerido para la validación del proyecto.

El firewall se conectará mediante un enlace troncal al SW-CPD, transportando las VLAN 10, 20, 30, 40, 50, 60, 70, 80 y 90.
