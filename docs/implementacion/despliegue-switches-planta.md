# Despliegue de switches de planta a partir de SW-CPD

## Objetivo

Para acelerar el laboratorio, SW-PBJ, SW-P1 y SW-P2 se desplegarán como clones de la máquina virtual SW-CPD. El clonado reutiliza la instalación de AOS-CX y las VLAN ya creadas, pero **no permite conservar sin cambios la configuración de identidad, gestión ni enlaces**.

La topología prevista es en estrella:

```text
                         OPNsense
                            |
                       TRUNK-FW-SWCPD
                            |
                          SW-CPD
                    ________|________
                   /        |        \
          TRUNK-SWCPD-SWPBJ TRUNK-CPD-P1 TRUNK-CPD-P2
                |          |          |
              SW-PBJ      SW-P1      SW-P2
```

Cada enlace entre dos switches se representa mediante un LAN Segment independiente de VMware. Un LAN Segment representa el medio/enlace Ethernet virtual; no equivale a una VLAN. Sobre un trunk pueden circular varias VLAN etiquetadas mediante IEEE 802.1Q.

## Precauciones antes de arrancar los clones

1. Clonar SW-CPD con la VM apagada.
2. Cuando VMware pregunte si la VM se ha movido o copiado, utilizar la opción que genere identidades/MAC nuevas para el clon.
3. No arrancar simultáneamente un clon que todavía conserve la IP de gestión VLAN70 de SW-CPD (192.168.70.10).
4. Mantener Adapter 1 conectado a VMnet1 para la administración OOB del simulador.
5. En cada clon, cambiar Adapter 2 desde `TRUNK-FW-SWCPD` al LAN Segment correspondiente a su uplink.
6. Verificar experimentalmente la correspondencia VMware Adapter -> puerto AOS-CX. En SW-CPD se comprobó Adapter 1 -> mgmt, Adapter 2 -> 1/1/1, Adapter 3 -> 1/1/2 y Adapter 4 -> 1/1/3. No se dará por supuesto que adaptadores posteriores mantienen la secuencia hasta comprobarlo.

## Identidad y gestión

| Switch | Hostname | IP VLAN70 GESTION | OOB laboratorio |
|---|---|---:|---|
| SW-CPD | SW-CPD | 192.168.70.10/24 | mgmt -> VMnet1 |
| SW-PBJ | SW-PBJ | 192.168.70.11/24 | mgmt -> VMnet1 |
| SW-P1 | SW-P1 | 192.168.70.12/24 | mgmt -> VMnet1 |
| SW-P2 | SW-P2 | 192.168.70.13/24 | mgmt -> VMnet1 |

La puerta de enlace de la red de gestión municipal es OPNsense VLAN70, 192.168.70.1. VMnet1 es exclusivamente una red OOB auxiliar del laboratorio y no forma parte de la arquitectura municipal.

## LAN Segments entre switches

Crear en VMware:

- `TRUNK-SWCPD-SWPBJ`
- `TRUNK-CPD-P1`
- `TRUNK-CPD-P2`

Cada segmento debe estar conectado exclusivamente a los adaptadores que representan los dos extremos de ese enlace.

## SW-PBJ — Planta Baja y Policía

Cambios tras clonar SW-CPD:

- Hostname: `SW-PBJ`.
- VLAN70: sustituir 192.168.70.10/24 por 192.168.70.11/24.
- Adapter 1: VMnet1 -> `mgmt`.
- Adapter 2: `TRUNK-SWCPD-SWPBJ` -> uplink trunk hacia SW-CPD.
- Eliminar o reconvertir configuraciones access heredadas de SW-CPD que no correspondan al nuevo switch.
- VLAN necesarias previstas en el uplink: 10 PLANTA_BAJA, 40 POLICIA, 60 IMPRESORAS, 70 GESTION, 80 WIFI_CORP y 90 WIFI_PUBLICA.
- Los puertos de usuario se configurarán como access VLAN10 o VLAN40 según su función.
- Los puertos de AP se definirán posteriormente según la forma elegida de representar gestión VLAN70 y SSID VLAN80/VLAN90 en el laboratorio.

## SW-P1 — Planta 1

Cambios tras clonar SW-CPD:

- Hostname: `SW-P1`.
- VLAN70: sustituir 192.168.70.10/24 por 192.168.70.12/24.
- Adapter 1: VMnet1 -> `mgmt`.
- Adapter 2: `TRUNK-CPD-P1` -> uplink trunk hacia SW-CPD.
- Eliminar o reconvertir configuraciones access heredadas.
- VLAN necesarias previstas en el uplink: 20 PLANTA_1, 60 IMPRESORAS, 70 GESTION, 80 WIFI_CORP y 90 WIFI_PUBLICA.
- Puertos de usuario: access VLAN20.

## SW-P2 — Planta 2 / CPD

Cambios tras clonar SW-CPD:

- Hostname: `SW-P2`.
- VLAN70: sustituir 192.168.70.10/24 por 192.168.70.13/24.
- Adapter 1: VMnet1 -> `mgmt`.
- Adapter 2: `TRUNK-CPD-P2` -> uplink trunk hacia SW-CPD.
- Eliminar o reconvertir configuraciones access heredadas.
- VLAN necesarias previstas en el uplink: 30 PLANTA_2, 50 SERVIDORES, 60 IMPRESORAS, 70 GESTION, 80 WIFI_CORP y 90 WIFI_PUBLICA.
- Puertos de usuario: access VLAN30.

La ubicación definitiva de los servidores físicos/virtuales respecto a SW-CPD y SW-P2 se mantendrá coherente con la topología final; si los servidores quedan conectados directamente a SW-CPD, VLAN50 no necesitará transportarse a SW-P2. Esta decisión debe cerrarse antes de fijar la lista definitiva de VLAN permitidas en ese trunk.

## SW-CPD — enlaces pendientes hacia plantas

SW-CPD conserva:

- Adapter 1 -> mgmt/VMnet1.
- Adapter 2 -> 1/1/1 -> `TRUNK-FW-SWCPD` -> OPNsense.
- Adapter 3 -> 1/1/2 -> access VLAN30 (validado).
- Adapter 4 -> 1/1/3 -> access VLAN80 (validado).

Se añadirán tres vNIC/enlaces para los trunks hacia SW-PBJ, SW-P1 y SW-P2. **No se asignarán todavía números de puerto AOS-CX por deducción.** Tras añadir cada adaptador se generará tráfico y se comprobará la tabla MAC/running-config para identificar su puerto real, igual que se hizo con los primeros adaptadores.

Una vez identificados, los tres puertos se configurarán como trunk y se limitarán a las VLAN necesarias para el switch remoto.

## Procedimiento de validación de cada clon

Para cada switch:

1. Arrancar únicamente después de cambiar su LAN Segment de uplink y evitar IP duplicada en VLAN70.
2. Comprobar `hostname`.
3. Comprobar acceso OOB por `mgmt`.
4. Verificar que VLAN70 tiene la IP única asignada.
5. Verificar el running-config del puerto uplink.
6. Conectar el extremo correspondiente en SW-CPD.
7. Confirmar aprendizaje MAC a través del trunk.
8. Probar ping desde la SVI VLAN70 del switch hacia 192.168.70.1.
9. Probar al menos una VLAN access representativa.
10. Ejecutar `write memory`.
11. Registrar resultado y evidencia.

## Criterio de seguridad y diseño

No se transportarán VLAN por un trunk si no son necesarias en el switch remoto. Esta restricción reduce dominios de capa 2 innecesarios y aplica un criterio de mínimo alcance. Para el futuro TFG de Ciberseguridad, esta decisión puede reutilizarse como evidencia de segmentación, reducción de superficie y control de comunicaciones internas.

## Estado

Documento inicialmente utilizado para el despliegue. El estado final validado se recoge en la guía de reproducción y en las evidencias P19. La nomenclatura final utiliza SW-PBJ y los trunks `TRUNK-FW-SWCPD`, `TRUNK-SWCPD-SWPBJ`, `TRUNK-SWCPD-SWP1` y `TRUNK-SWCPD-SWP2`.
