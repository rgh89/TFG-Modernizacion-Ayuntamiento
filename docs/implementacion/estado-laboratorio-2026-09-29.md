# Estado del laboratorio — 29/09/2026

## Objetivo de la sesión
Validar el camino real PC -> switch AOS-CX -> trunk 802.1Q -> OPNsense, corregir el mapeo de interfaces virtuales, dejar operativas VLAN30 y VLAN70, y desplegar DHCP en WIFI_CORP (VLAN80).

## Hallazgo principal: mapeo real de vNIC del AOS-CX
Se comprobó experimentalmente que la primera vNIC de la OVA corresponde a la interfaz `mgmt`, por lo que existe un desplazamiento respecto a los puertos de datos:

| VMware SW-CPD | AOS-CX | Uso actual |
|---|---|---|
| Adapter 1 | mgmt | VMnet1, gestión OOB del simulador |
| Adapter 2 | 1/1/1 | TFG-TRUNK hacia OPNsense |
| Adapter 3 | 1/1/2 | ACCESS VLAN30 / PC-IT |
| Adapter 4 | 1/1/3 | ACCESS VLAN80 / cliente de prueba WIFI_CORP |

No debe deducirse el mapeo por el estado Up/Down mostrado por AOS-CX; se validó generando tráfico y observando la tabla MAC.

## Gestión del switch
La interfaz dedicada `mgmt` recibe por DHCP en VMnet1 la dirección temporal `192.168.29.131/24`, desde la que funciona la GUI del AOS-CX.

La antigua VLAN29 de gestión temporal fue eliminada por completo. VMnet1 y la interfaz `mgmt` son auxiliares del laboratorio y no forman parte de la arquitectura municipal.

## Trunk SW-CPD — OPNsense
El trunk definitivo del laboratorio es:
- AOS-CX: `1/1/1`
- VMware SW-CPD: Adapter 2
- LAN Segment: `TFG-TRUNK`
- OPNsense: Adapter 3 / `em2`
- VLAN permitidas: 1,10,20,30,40,50,60,70,80,90
- VLAN70 se mantiene etiquetada: `vlan trunk native 70 tag`

## VLAN30 PLANTA_2 validada
Configuración final:
- PC-IT: `192.168.30.11/24` durante la prueba.
- Gateway: OPNsense `192.168.30.1/24`.
- SW-CPD `1/1/2`: ACCESS VLAN30.
- SW-CPD `1/1/1`: trunk hacia OPNsense.

La SVI temporal `192.168.30.2/24` del switch se utilizó únicamente para diagnóstico y posteriormente se eliminó. El switch queda en capa 2 para VLAN30 y OPNsense es el gateway.

La tabla ARP permitió demostrar que `192.168.30.1` se resolvía a través de VLAN30 y del puerto `1/1/1`. El ping comenzó a responder al añadir temporalmente una regla ICMP en OPNsense desde PLANTA_2 hacia This Firewall. Esto confirmó que el problema final era de política de firewall y no de switching/trunk.

## VLAN70 GESTION
Se conserva:
- OPNsense: `192.168.70.1/24`.
- SW-CPD: `192.168.70.10/24`.
- Tráfico VLAN70 etiquetado por `1/1/1`.

La conectividad entre switch y OPNsense está validada.

## VLAN80 WIFI_CORP y Kea DHCP
OPNsense:
- WIFI_CORP: `192.168.80.1/24`.
- Kea DHCPv4 habilitado en WIFI_CORP y WIFI_PUBLICA.
- Pool WIFI_CORP: `192.168.80.50-192.168.80.200`.
- Pool WIFI_PUBLICA: `192.168.90.50-192.168.90.200`.

SW-CPD:
- `1/1/3` quedó finalmente como ACCESS VLAN80.
- Durante el montaje la GUI no eliminó la configuración trunk antigua; la tabla MAC mostró el cliente en VLAN70. La configuración efectiva se comprobó con `show running-config interface 1/1/3` y se corrigió por CLI.
- Tras la corrección, el cliente fue aprendido en VLAN80.

Validación:
- Se reutilizó temporalmente PC-IT como cliente WIFI_CORP.
- Kea asignó correctamente `192.168.80.50`.
- Queda demostrado el recorrido cliente -> ACCESS VLAN80 -> trunk 802.1Q -> OPNsense -> Kea DHCP.

## Reglas WIFI_CORP creadas durante la sesión
Ya creadas:
1. Permitir DNS TCP/UDP desde WIFI_CORP net a `192.168.50.10:53`.
2. Permitir SMB TCP desde WIFI_CORP net a `192.168.50.11:445`.
3. Alias `IMPRESORAS`: `192.168.60.10-14` como hosts individuales.
4. Permitir impresión RAW TCP/9100 desde WIFI_CORP net al alias IMPRESORAS.
5. Alias `REDES_INTERNAS`: redes `192.168.10.0/24` a `192.168.90.0/24` correspondientes a VLAN10,20,30,40,50,60,70,80,90.

Pendiente de confirmar/crear al retomar:
- Bloqueo WIFI_CORP -> REDES_INTERNAS, situado después de DNS/SMB/impresión.
- Permiso WIFI_CORP -> any para Internet, situado después del bloqueo interno.

## Reglas temporales
No eliminar todavía hasta completar las políticas definitivas:
- TEMP ICMP PLANTA_2 -> This Firewall.
- TEMP ICMP GESTION -> This Firewall.
- Reglas por defecto de LAN auxiliar/VMnet1 necesarias para administración del laboratorio.

Al finalizar se sustituirán las reglas TEMP por la política definitiva y se verificará que las VLAN municipales no contienen reglas generales de allow-any que rompan la denegación por defecto.

## Lecciones técnicas documentables
1. La configuración lógica correcta no compensa un mapeo incorrecto de vNIC.
2. La tabla MAC y ARP son pruebas más fiables que asumir el puerto por numeración o por el estado visual del simulador.
3. ARP puede demostrar llegada de capa 2 aunque ICMP esté bloqueado por el firewall.
4. La GUI del simulador debe verificarse contra la running-config cuando se cambia un puerto de trunk a access.
5. Diagnóstico utilizado: equipo -> vNIC/LAN Segment -> access -> VLAN -> switch -> trunk 802.1Q -> em2 -> interfaz VLAN -> regla -> destino.


## Continuación — despliegue de switches de planta (01/10/2026)

Se decidió completar la topología con clones de la OVA AOS-CX para representar SW-PB, SW-P1 y SW-P2. Los clones parten de la configuración del SW-CPD y se personalizan antes de conectarlos a la topología productiva del laboratorio.

### Recuperación de gestión OOB de SW-CPD

Tras un reinicio, SW-CPD dejó temporalmente de ser accesible por GUI. `show interface mgmt` mostró `Admin State: up`, pero `Link State: down` y ausencia de IPv4. Se comprobó el adaptador VMware de gestión, se recuperó el enlace VMnet1 y DHCP volvió a asignar `192.168.29.131`.

Este incidente confirma que la red `192.168.29.0/24` corresponde exclusivamente a la gestión OOB del laboratorio y es independiente de VLAN70.

### Personalización de SW-PB

Estado confirmado:
- hostname: `SW-PB`;
- interfaz `mgmt`: DHCP sobre VMnet1, dirección observada `192.168.29.132`;
- SVI de gestión municipal VLAN70: `192.168.70.11/24`;
- VLAN29 eliminada del clon;
- SW-CPD conserva VLAN70 `192.168.70.10/24`.

Direcciones previstas para el resto:
- SW-P1: `192.168.70.12/24`;
- SW-P2: `192.168.70.13/24`.

### Criterio para los trunks entre switches

En el diseño físico de producción se reservarán los puertos finales/uplink de los switches para enlaces de infraestructura. El simulador AOS-CX expone interfaces hasta `1/1/52`, pero la OVA utilizada en VMware dispone únicamente de 10 adaptadores virtuales. Por ello no se fuerza una correspondencia artificial con los últimos puertos físicos.

En el laboratorio se utilizarán interfaces virtuales realmente disponibles. Esta diferencia afecta solo a la numeración física, no a la funcionalidad evaluada: trunk 802.1Q, transporte de VLAN y restricción de VLAN permitidas.

Se ha definido el primer enlace entre switches como:
- LAN Segment VMware: `TRUNK-SWCPD-PB`;
- SW-CPD: puerto de laboratorio previsto `1/1/4`;
- SW-PB: puerto de laboratorio `1/1/1`.

La configuración trunk todavía debe aplicarse y validarse antes de considerar el enlace operativo.

### Criterio de documentación

La memoria distinguirá expresamente entre:
1. **Diseño de producción:** puertos finales/uplink reservados para trunks.
2. **Implementación de laboratorio:** puertos asociados a las vNIC disponibles de VMware.

No se presentará la numeración de puertos del laboratorio como si fuese la instalación física definitiva.
