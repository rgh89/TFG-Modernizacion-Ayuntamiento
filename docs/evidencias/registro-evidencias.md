# Registro maestro de evidencias

## Estado final

La campaña experimental P01-P19 está cerrada: **P01-P15 PASS, P16 PARCIAL y P17-P19 PASS**. Este registro resume las evidencias finales disponibles y evita mantener como pendientes capturas que ya no forman parte del cierre.

| Prueba | Resultado | Evidencia principal disponible | Uso |
|---|---|---|---|
| P01 | PASS | Topología LLDP, acceso de gestión e inventario VMware | Arquitectura |
| P02 | PASS | VLAN en SW-CPD y OPNsense | RQ1/H1 |
| P03 | PASS | trunk OPNsense ↔ SW-CPD y tags 802.1Q | RQ1/H1 |
| P04 | PASS | trunks SW-CPD ↔ SW-PBJ/SW-P1/SW-P2 | RQ1/H1 |
| P05 | PASS | PC-IT autorizado y usuarios bloqueados hacia gestión | RQ1/H1, RQ2/H2 |
| P06 | PASS | DHCP WIFI_CORP/WIFI_PUBLICA y leases | RQ3/H3 |
| P07 | PASS | resolución DNS y localización del DC | RQ2/H2 |
| P08 | PASS | unión Samba/Winbind a AD y resolución de identidades | RQ2/H2 |
| P09 | PASS | acceso, escritura y lectura Samba autorizados | RQ2/H2 |
| P10 | PASS | acceso Samba denegado a usuario no autorizado | RQ2/H2 |
| P11 | PASS | administración SSH autorizada | RQ2/H2 |
| P12 | PASS | TCP hacia dos destinos de gestión sin conexión establecida; acceso SMB autorizado (no se acredita qué regla provocó cada fallo) | RQ2/H2 |
| P13 | PASS | CUPS/IPP y trabajo procesado | RQ2/H2 |
| P14 | PASS | WiFi pública: Internet permitido e internos/DMZ bloqueados | RQ3/H3 |
| P15 | PASS | WiFi corporativa: accesos previstos, gestión restringida y TCP/443 a WEB01 (no prueba TLS integral) | RQ3/H3 |
| P16 | PARCIAL | servicio web local, aislamiento DMZ e identidad del cliente WAN simulado | RQ2/H2 |
| P17 | PASS | WireGuard, SMB permitido, bloqueos, DNS/Internet y política | RQ2/H2 |
| P18 | PASS | secuencia WAN principal → failover → backup → failback | RQ4/H4 |
| P19 | PASS | inventario, redes VMware, interfaces/VLAN, versiones y backup OPNsense | Reproducibilidad |

## Criterios de conservación

Las capturas originales completas pueden mantenerse en almacenamiento externo privado. GitHub no necesita contener todas las imágenes: debe conservar la trazabilidad documental, los resultados estructurados y, si se versionan imágenes, una selección final saneada.

No se versionan máquinas virtuales, ISO, OVA, VMDK, contraseñas, claves privadas WireGuard, PSK, licencias ni exports completos que puedan contener secretos.

## Observaciones de cierre

### P12

Las capturas finales muestran intentos TCP sin conexión desde PC-Urbanismo a OPNsense (80) y SW-CPD (443), más conectividad SMB permitida hacia FS01 (445). **Un TCP no establecido no identifica de manera concluyente el firewall ni la regla causante**: también puede influir la disponibilidad del servicio. Las pruebas SSH anotadas en el CSV no deben presentarse como imágenes consolidadas si no están disponibles. No debe describirse una captura como log BLOCK de OPNsense si ese archivo no forma parte del conjunto final conservado.

### P16

P16 permanece **PARCIAL**. Se verificaron el funcionamiento local de SRV-WEB01 y el aislamiento de la DMZ respecto a los recursos internos evaluados. También se documentó el cliente WAN simulado. Aunque se configuró DNAT TCP/443 hacia SRV-WEB01, no se demostró de extremo a extremo la publicación HTTPS desde el cliente externo simulado.

La selección final no incluye una captura de `SYN-RECV`; por tanto, no se utiliza esa observación como evidencia visual consolidada.

### P18

P18 acredita el failover y failback de la conectividad exterior. La secuencia observada fue WAN principal → WAN_BACKUP → WAN principal, manteniéndose operativos DNS y HTTPS. No se documentaron de forma reproducible tiempos de conmutación, recuperación o pérdida de paquetes, por lo que no se presenta como una prueba completa de alta disponibilidad.

### P19

Las configuraciones de los switches AOS-CX se guardaron mediante las opciones de persistencia disponibles en su interfaz de administración. No existen capturas finales de comandos `write memory` que deban citarse como evidencia.

OPNsense dispone de un backup XML final. El XML completo debe conservarse fuera del repositorio cuando contenga secretos; para Git solo es apropiada una versión saneada.

## Incidencias con valor documental

- **INC-01:** bucle L2 causado por un LAN Segment compartido entre interfaces de impresora; se corrigió separando los segmentos por planta y se normalizó la topología LLDP.
- **INC-10:** el DNS de WIFI_PUBLICA quedó inicialmente afectado por la precedencia de una regla de bloqueo; se corrigió priorizando el permiso DNS al propio firewall antes del bloqueo general.

Estas incidencias se conservan como material de discusión técnica y no modifican el resultado final de las pruebas asociadas.
