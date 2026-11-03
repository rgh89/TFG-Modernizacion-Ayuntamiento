# Matriz maestra de maquetación y evidencias

> Documento de trabajo para convertir las evidencias técnicas P01-P19 en una memoria académica legible, trazable y sin capturas redundantes.

## Criterio editorial

Las evidencias se distribuyen en tres niveles:

1. **Cuerpo de la memoria:** solo figuras que ayudan a comprender la arquitectura, una decisión de diseño o un resultado especialmente relevante.
2. **Anexo A — Evidencias de la campaña experimental:** selección suficiente para demostrar P01-P19 sin trasladar al cuerpo todas las capturas.
3. **Archivo externo / repositorio:** el conjunto original de evidencias puede conservarse externamente; Git mantiene la trazabilidad, resultados y documentación necesaria. No es obligatorio versionar todas las capturas.

No se fuerza una captura por cada comprobación. Se priorizan legibilidad, trazabilidad y correspondencia con los resultados realmente demostrados.

## Estructura final de anexos

- **Anexo A. Evidencias de la campaña experimental:** P01-P19.
- **Anexo B. Configuración del entorno experimental.**
- **Anexo C. Matriz de comunicaciones y direccionamiento.**
- **Anexo D. Reproducibilidad del entorno experimental.**

## Matriz P01-P19

| Prueba | Resultado | Criterio final de evidencia | Relación principal |
|---|---|---|---|
| P01 | PASS | Topología, acceso a OPNsense e inventario VMware | soporte |
| P02 | PASS | VLAN en SW-CPD | RQ1/H1 |
| P03 | PASS | trunk OPNsense-SW-CPD | RQ1/H1 |
| P04 | PASS | trunks de los tres switches de planta | RQ1/H1 |
| P05 | PASS | gestión autorizada y bloqueos desde usuarios | RQ1/H1, RQ2/H2 |
| P06 | PASS | DHCP corporativo, público y leases | RQ3/H3 |
| P07 | PASS | DNS y localización del DC | RQ2/H2 |
| P08 | PASS | unión al dominio e identidades AD | RQ2/H2 |
| P09 | PASS | Samba autorizado | RQ2/H2 |
| P10 | PASS | Samba denegado | RQ2/H2 |
| P11 | PASS | SSH administrativo autorizado | RQ2/H2 |
| P12 | PASS | TCP de gestión no establecido desde PC-Urbanismo hacia OPNsense/SW-CPD; SMB autorizado hacia FS01. No atribuir un log BLOCK inexistente al conjunto final | RQ2/H2 |
| P13 | PASS | CUPS, IPP y trabajo procesado | RQ2/H2 |
| P14 | PASS | WiFi pública: Internet permitido e internos/DMZ bloqueados | RQ3/H3 |
| P15 | PASS | WiFi corporativa: servicios autorizados, gestión restringida y conectividad **TCP/443** hacia WEB01 (sin prueba TLS completa) | RQ3/H3 |
| P16 | PARCIAL | WEB01 local + aislamiento DMZ + identidad del cliente WAN simulado | RQ2/H2 |
| P17 | PASS | WireGuard, SMB permitido, bloqueos, Internet y política | RQ2/H2 |
| P18 | PASS | secuencia normal → failover → backup → failback | RQ4/H4 |
| P19 | PASS | inventario, redes/interfaces/VLAN, versión y backup OPNsense; persistencia documentada | soporte |

## Selección final del Anexo A

Las **ilustraciones** de la versión PDF revisada del TFG (121 páginas, noviembre de 2026) tienen numeración correlativa. Este mapa sirve para localizar las capturas **dentro de ese PDF**; no implica que los ficheros originales de cada captura se encuentren en Git.

| Prueba | Ilustraciones en el PDF | Contenido |
|---|---|---|
| P01 | 3–5 | LLDP, gestión OPNsense e inventario VMware |
| P02 | 6 | VLAN SW-CPD |
| P03 | 7 | Trunk OPNsense–SW-CPD |
| P04 | 8–10 | Trunks hacia los tres switches de planta |
| P05 | 11–14 | PC-IT autorizado y accesos de usuarios rechazados |
| P06 | 15–17 | DHCP de los dos segmentos lógicos Wi-Fi |
| P07 | 18–19 | DNS y localización AD |
| P08 | 20–21 | Unión a AD e identidades |
| P09 | 22 | Samba autorizado |
| P10 | 23 | Samba denegado |
| P11 | 24 | SSH administrativo |
| P12 | 25–26 | TCP de gestión no establecido y SMB permitido; **no** registro de firewall BLOCK |
| P13 | 27–29 | CUPS, IPP y trabajo impreso |
| P14 | 30–34 | WIFI_PUBLICA |
| P15 | 35–38 | WIFI_CORP, TCP/443 de WEB01 incluido |
| P16 | 39–41 | Servicio WEB01 local, aislamiento DMZ y cliente WAN |
| P17 | 42–47 | VPN WireGuard |
| P18 | 48–54 | Failover/failback WAN |
| P19 | 55 | Exportación OPNsense; documentación adicional en anexos B y D |

Las ilustraciones **1–2** se encuentran en el capítulo 3 (escenario inicial y topología), y **56–61** corresponden a la documentación complementaria de los anexos B y D. El índice del PDF entregable debe actualizarse a partir de los pies existentes, sin renombrarlos.

## Tratamiento de P16

P16 se mantiene como **PARCIAL**. La selección final acredita el funcionamiento local de HTTP/HTTPS en SRV-WEB01, el aislamiento de la DMZ respecto a los recursos internos evaluados y la identidad del cliente WAN simulado. Se configuró DNAT TCP/443 hacia SRV-WEB01, pero la publicación HTTPS no pudo demostrarse de extremo a extremo.

No se utiliza como evidencia final una captura de `SYN-RECV` ni se afirma que el conjunto visual demuestre el procesamiento completo de DNAT.

## Tratamiento de P18

P18 se mantiene como **PASS** para RQ4/H4. Se documentó la secuencia WAN principal → caída controlada → WAN_BACKUP → recuperación → failback automático. DNS y HTTPS permanecieron operativos durante la validación. No se documentaron de forma reproducible tiempos de conmutación, recuperación o pérdida de paquetes, por lo que no se presenta como una prueba completa de alta disponibilidad.

## Tratamiento de P19

P19 se mantiene como **PASS** y tiene función metodológica. Las configuraciones de los switches se guardaron mediante las opciones de persistencia disponibles en su interfaz de administración. No existen capturas finales de `write memory`; por tanto, no deben citarse como evidencia.

El backup XML completo de OPNsense se conserva fuera de Git si contiene secretos. Solo una versión saneada sería apta para versionado.

## Conservación de evidencias y máquinas virtuales

Las máquinas virtuales originales pueden conservarse en almacenamiento externo privado y no deben subirse a Git. Las evidencias originales también pueden mantenerse en almacenamiento externo; para Git es suficiente conservar documentación, resultados, índices de evidencias y, si se desea, una selección saneada de capturas.

Antes de publicar o compartir cualquier artefacto debe comprobarse que no contenga contraseñas, claves WireGuard, PSK, hashes sensibles, licencias u otros secretos.
