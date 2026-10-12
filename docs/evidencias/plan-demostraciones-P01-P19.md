# Plan de demostraciones P01-P19

Este documento guía la campaña final de validación. Cada prueba debe registrar fecha, origen/destino, procedimiento, resultado esperado, resultado observado, PASS/FAIL y evidencia asociada.

## Organización de evidencias

- `docs/evidencias/00-arquitectura/`: topología final.
- `docs/evidencias/01-vmware/`: VM, redes virtuales y adaptadores.
- `docs/evidencias/02-switching-vlan/`: VLAN, trunks y gestión.
- `docs/evidencias/03-opnsense-firewall/`: interfaces, aliases, reglas y logs.
- `docs/evidencias/04-ad-dns/`: AD y DNS.
- `docs/evidencias/05-samba-permisos/`: integración AD, Samba y permisos.
- `docs/evidencias/06-impresion/`: VLAN60 e impresión.
- `docs/evidencias/07-wifi/`: WIFI_CORP y WIFI_PUBLICA.
- `docs/evidencias/08-dmz-web/`: WEB01, HTTP/HTTPS y aislamiento.
- `docs/evidencias/09-vpn/`: WireGuard y mínimo privilegio.
- `docs/evidencias/10-wan-failover/`: failover/failback.
- `docs/evidencias/11-persistencia/`: persistencia/reproducibilidad.

Nombre recomendado: `PXX_EV-YY_descripcion_YYYYMMDD.ext`.

## Evidencias de implementación

### VMware
Conservar: vista general de VM; adaptadores de OPNsense; asociación del trunk hacia SW-CPD; redes de WAN principal y respaldo; y adaptadores representativos de clientes/servidores. No es necesario documentar cada pantalla de instalación del sistema operativo.

### OPNsense
Conservar: Assignments/VLAN; gateways y grupo WAN_FAILOVER; aliases relevantes; reglas representativas de permiso/bloqueo; política VPN; DNS de DMZ; y Live View de PASS/BLOCK.

### Switching
Conservar: VLAN en SW-CPD; trunk OPNsense-SW-CPD; trunks hacia plantas; VLAN70 de gestión; acceso VLAN100 de WEB01 y configuración final persistente.

### Servidores
Conservar solo configuración relevante: AD/DNS de DC01; integración AD, red y Samba de FS01; red/DNS y Apache HTTP/HTTPS de WEB01.

## P01-P19

| Prueba | Demostración | Evidencia principal | Relación |
|---|---|---|---|
| P01 | Topología e inventario lógico | topología final + VMware | Arquitectura |
| P02 | VLAN 10-100 | show vlan/configuración SW-CPD | RQ1/H1 |
| P03 | Trunk OPNsense-SW-CPD | configuración 802.1Q | RQ1/H1 |
| P04 | Trunks SW-CPD-plantas | trunks y VLAN permitidas | RQ1/H1 |
| P05 | Gestión VLAN70 | PC-IT accede a gestión | RQ1/RQ2 |
| P06 | DHCP WIFI_CORP/WIFI_PUBLICA | lease/ipconfig de VLAN80 y 90 | RQ3/H3 |
| P07 | AD/DNS | dominio + resolución DNS | Soporte |
| P08 | Debian integrado en AD | usuario/grupo AD desde FS01 | Soporte |
| P09 | Samba autorizado | acceso/escritura permitida | RQ2/H2 |
| P10 | Samba no autorizado | denegación y permisos | RQ2/H2 |
| P11 | Administración autorizada | SSH FS01 + RDP/RSAT DC01 | RQ2/H2 |
| P12 | Default-deny inter-VLAN | cliente negativo + log BLOCK | RQ2/H2 |
| P13 | Impresión segmentada | acceso autorizado VLAN60 | RQ2/H2 |
| P14 | WIFI_PUBLICA aislada | Internet sí + red interna no | RQ3/H3 |
| P15 | WIFI_CORP | servicios corporativos previstos | RQ3/H3 |
| P16 | DMZ | HTTP/HTTPS permitido + aislamiento interno | RQ2/H2 |
| P17 | WireGuard | handshake + SMB permitido + bloqueos | RQ2/H2 |
| P18 | Failover/failback WAN | estados antes/durante/después + tiempo de recuperación si puede medirse de forma reproducible | Disponibilidad |
| P19 | Persistencia y reproducibilidad | configuración persistente, inventario y reconstrucción documentada | Reproducibilidad |

## Evidencias concretas recomendadas

- P01: `P01_EV-01_topologia-final` y vista general VMware.
- P02: `P02_EV-02_vlan-sw-cpd`.
- P03: `P03_EV-03_trunk-fw-swcpd`.
- P04: `P04_EV-04_trunks-plantas`.
- P05: evidencias finales `P05_EV01_configuracion_pcit.png`, `P05_EV02_acceso_gestion_sw-cpd.png`, `P05_EV03_bloqueo_acceso_gestion_desde_usuario_01.png` y `P05_EV03_bloqueo_acceso_gestion_desde_usuario_02.png`.
- P06: evidencias finales principales `P06_EV01_dhcp_wifi_corporativa.png`, `P06_EV03_dhcp_wifi_publica.png` y `P06_EV05_leases_dhcp_opnsense.png`; `P06_EV02_gateway_wifi_corporativa.png` y `P06_EV04_gateway_wifi_publica.png` se conservan como observación complementaria de ICMP bloqueado.
- P07: `P07_EV-08_ad`, `P07_EV-09_dns`.
- P08: `P08_EV-10_union-dominio`, `P08_EV-11_usuario-grupo-ad`.
- P09: `P09_EV-13_samba-autorizado`.
- P10: `P10_EV-14_samba-denegado`, `P10_EV-15_permisos-herencia`.
- P11: `P11_EV-16_ssh-fs01`, `P11_EV-18_rdp-dc01`.
- P12: `P12_EV-24_default-deny`, `P12_EV-25_log-block`.
- P13: `P13_EV-23_impresion-autorizada`.
- P14: `P14_EV01_identidad_wifi_publica.png`, `P14_EV02_dns_internet_wifi_publica.png`, `P14_EV03_bloqueo_redes_internas_01.png`, `P14_EV03_bloqueo_redes_internas_02.png`, `P14_EV04_bloqueo_dmz_wifi_publica.png`, `P14_EV05_navegacion_internet_wifi_publica.png`, `P14_EV06_bloqueo_web_dmz_navegador.png`; incidente DNS asociado a INC-10.
- P15: `P15_EV01_identidad_wifi_corporativa.png`, `P15_EV02_dns_corporativo_wifi.png`, `P15_EV03_servicios_corporativos_wifi.png`, `P15_EV04_bloqueo_gestion_wifi.png`, `P15_EV05_dmz_wifi_corporativa.png`, `P15_EV06_internet_wifi_corporativa.png`, `P15_EV08_acceso_cups_wifi_corporativa.png`.
- P16: `P16_EV-29_web01`, `P16_EV-30_dmz-bloqueo-interno`, `P16_EV-31_corp-web`.
- P17: `P17_EV-41_handshake`, `P17_EV-42_smb-fs01`, `P17_EV-43_bloqueo-gestion`, `P17_EV-44_bloqueo-dc`, `P17_EV-45_internet`.
- P18: `P18_EV-35_wan1-caida`, `P18_EV-36_salida-backup`, `P18_EV-37_wan1-recuperada`, `P18_EV-38_failback`.
- P19: inventario VMware/OPNsense/AOS-CX, `startup-config`/`running-config`, backup OPNsense, servicios y clientes representativos.

## Wireshark

Usarlo solo donde aporte evidencia adicional: una captura representativa de trunk/802.1Q si resulta viable, HTTP frente a HTTPS, WireGuard cifrado y opcionalmente failover. Guardar PCAPNG junto a la prueba correspondiente. Evitar datos sensibles.

## Estado de la campaña formal

- P01-P04: cerradas y superadas con evidencia de topología, VLAN y trunks.
- P05: cerrada y superada; PC-IT autorizado a SW-CPD 192.168.70.10 y clientes Intervención/Urbanismo bloqueados.
- P06: cerrada y superada; DHCP de VLAN80/VLAN90 correlacionado entre clientes y leases de Kea.
- P07-P13: cerradas y superadas con las evidencias funcionales consolidadas en el registro maestro.
- P14: cerrada y superada. WIFI_PUBLICA obtiene 192.168.90.50/24, resuelve mediante 192.168.90.1, navega por Internet y queda aislada de DC01, FS01, gestión y DMZ. La incidencia de precedencia de la regla DNS se resolvió y queda documentada como INC-10.
- P15: cerrada y superada. WIFI_CORP obtiene 192.168.80.50/24, resuelve el dominio mediante DC01 y nombres externos mediante OPNsense; alcanza FS01/SMB y PRN-01/IPP-CUPS, accede funcionalmente a CUPS, mantiene bloqueada la gestión y dispone de acceso HTTPS a WEB01/DMZ e Internet.
- P16: cerrada como PARCIAL por limitación experimental de la topología WAN simulada; DNAT, llegada del SYN y aislamiento DMZ demostrados, sin handshake externo completo.
- P17: cerrada y superada. WireGuard activo; SMB a FS01 permitido; DC01 y Gestión bloqueados; DNS e Internet por el túnel validados y correlacionados con reglas/Live View.
- P18: cerrada y superada. Se validó WAN_DHCP Tier 1 → WAN_BACKUP_DHCP Tier 2 durante caída controlada → retorno automático a Tier 1, manteniendo DNS/HTTPS; IP públicas 2.155.114.153 → 77.211.5.162 → 2.155.114.153.
- P19: cerrada y superada. Inventario VMware, redes virtuales, interfaces/VLAN OPNsense, backup, persistencia AOS-CX y startup-config de SW-CPD evidenciados.

## Resultados ya validados durante la implementación

Se reutilizarán, sin repetir innecesariamente: failover/failback WAN; WireGuard y su política de mínimo privilegio; DNS de DMZ mediante Unbound; acceso HTTP/HTTPS corporativo a WEB01; AD con RPC dinámico; y corrección del gateway de FS01.

## Flujo de cierre

Tras cada PXX: guardar la evidencia, actualizar el registro maestro, trasladar el resultado observado a `docs/memoria/07-experimentos-resultados.md` y registrar cualquier desviación real como incidencia. No declarar PASS sin evidencia.


## Revisión externa y posibles refuerzos

Como segunda opinión se han considerado pruebas adicionales. No se incorporarán automáticamente: solo aquellas que refuercen una RQ/H o una característica ya incluida en el alcance.

- **P12/P14/P16/P17 — Nmap selectivo:** una enumeración controlada de puertos desde orígenes representativos puede reforzar la evidencia de servicios expuestos frente a servicios bloqueados. No se plantea como pentesting, sino como verificación de la política de comunicaciones.
- **P18 — tiempo de recuperación:** además del cambio de WAN e IP pública, registrar el tiempo aproximado desde la caída de WAN1 hasta la recuperación de conectividad por WAN_BACKUP y, si es reproducible, el failback.
- **P18 — extensión opcional PBR:** sin modificar la arquitectura final, puede realizarse una demostración temporal en la que un flujo/origen de prueba use WAN_BACKUP mientras otro mantiene WAN1. Se verificaría la salida simultánea por ambos operadores y después se restauraría la configuración de referencia. Solo se ejecutará si aporta evidencia clara sin comprometer el cierre del TFG; no se considerará SD-WAN.
- **Matriz origen-destino:** resumir varios PASS/BLOCK en una matriz final permite demostrar de forma compacta el comportamiento default-deny.
- **HTTPS:** conservar evidencia de negociación/acceso HTTPS y explicar el certificado autofirmado; desplegar PKI queda fuera del alcance.
- **Rendimiento/iperf3:** no se añade por defecto porque las RQ/H actuales no evalúan throughput ni latencia. Solo tendría sentido si se reformula explícitamente una pregunta de investigación.

Las pruebas ofensivas amplias, pentesting, escaneo de vulnerabilidades, IDS/IPS, SIEM, ENS/MAGERIT y hardening sistemático quedan reservados para el TFG de Ciberseguridad.

## Decisiones pendientes antes del cierre

Estas propuestas quedan registradas para revisión conjunta antes de modificar el laboratorio:

- **Multi-WAN/PBR:** mantener como referencia el failover/failback Tier 1/Tier 2 ya validado. Valorar únicamente una demostración temporal de PBR con ambas WAN en uso; el balanceo avanzado, SLA y SD-WAN se reservan preferentemente para un futuro trabajo de Telemática.
- **VPN de usuarios:** WireGuard permanece implementado y validado. Comparar documentalmente con OpenVPN en autenticación, revocación, gestión de usuarios y trazabilidad antes de decidir cualquier cambio. Una evaluación profunda de identidad, auditoría y seguridad VPN encaja mejor en Ciberseguridad.
- **Impresión:** revisar P13 para demostrar que VLAN60 aísla los dispositivos sin imponer una asociación rígida impresora-departamento. Valorar acceso transversal controlado desde redes corporativas y bloqueo desde orígenes no autorizados, permitiendo contingencia operativa ante averías.
- **VLSM:** no redireccionar el laboratorio. Añadir, si aporta claridad, un dimensionamiento teórico breve que demuestre cómo podrían ajustarse las subredes en producción.
- **Nmap:** incorporar únicamente escaneos focalizados como verificación de exposición en pruebas de red; el escaneo de vulnerabilidades y pentesting quedan para Ciberseguridad.
- **P18 cuantitativo:** medir, si resulta reproducible, tiempo de recuperación y/o paquetes perdidos durante failover/failback.
- **Testbed y continuidad académica:** describir la infraestructura final como banco de pruebas y línea base funcional y segmentada reutilizable para investigación posterior. Evitar denominarla de antemano «línea base segura», ya que el TFG de Ciberseguridad deberá evaluar su postura de seguridad.
- **RQ actuales:** no reformularlas automáticamente. En particular, conservar la RQ relativa a WIFI_CORP/WIFI_PUBLICA mientras P06, P14 y P15 formen parte del diseño experimental. P18 continúa como prueba complementaria de disponibilidad salvo decisión metodológica posterior.

## Revisión técnica final previa a la congelación del laboratorio

Se realizó una revisión crítica externa de la arquitectura ya implementada con el objetivo exclusivo de detectar incoherencias que obligasen a modificar el laboratorio antes de congelarlo. La primera revisión planteó como posibles problemas el esquema DNS, el policy routing Multi-WAN, la continuidad de WireGuard durante failover, el descubrimiento de impresoras entre VLAN, el enrutamiento inter-VLAN centralizado en OPNsense y el tratamiento de la VLAN nativa. Tras contrastar esas observaciones con la configuración real, se obtuvo la siguiente decisión de trabajo:

- **DNS — verificación parcial consolidada:** DHCP solo está activo en VLAN80 WIFI_CORP y VLAN90 WIFI_PUBLICA. P14 confirmó que WIFI_PUBLICA utiliza OPNsense `192.168.90.1` como DNS y no el DNS de Active Directory; tras corregir la precedencia de reglas, la resolución externa quedó validada. WEB01/DMZ utiliza Unbound en `192.168.100.1`. Los equipos dependientes del dominio mantienen SRV-DC01 `192.168.50.10` como DNS. P15 confirmó WIFI_CORP: resolución de dominio mediante SRV-DC01 `192.168.50.10`, resolución externa mediante OPNsense `192.168.80.1`, y acceso a los servicios corporativos previstos.
- **Policy routing hacia DMZ — incidencia ya corregida y validada:** VLAN100 fue incorporada a `IP_VLAN` tras detectar el problema de policy routing. El acceso corporativo HTTP/HTTPS a WEB01 y el comportamiento de aislamiento posterior quedaron validados. No se modifica de nuevo sin una evidencia de fallo.
- **Red WireGuard en el alias — sin cambio automático:** no se considera necesario añadir 10.10.100.0/24 al alias por mera precaución. Las reglas se evaluarán según el flujo real y solo se cambiará la configuración si una prueba demuestra un problema.
- **WireGuard y failover — limitación documentable, no requisito bloqueante:** P18 valida continuidad básica de conectividad mediante WAN principal/respaldo; no exige migración transparente de una sesión VPN establecida entre dos direcciones públicas. Una renegociación/reconexión tras el cambio de WAN no invalida el objetivo actual.
- **Impresión VLAN60 — diseño defendible:** no se requiere mDNS/WSD entre VLAN. La impresión puede resolverse mediante direccionamiento/cola centralizada y reglas explícitas. Antes de describir un mecanismo concreto (RAW/LPR/CUPS/GPO) se comprobará cuál está realmente representado en el laboratorio.
- **Router-on-a-stick mediante OPNsense — decisión de diseño:** se mantiene el enrutamiento inter-VLAN centralizado para aplicar inspección stateful y política default-deny. El posible coste de rendimiento se documenta como trade-off; no se migra el routing a los switches para este TFG.
- **VLAN1/native VLAN — sin modificación por buena práctica:** las VLAN funcionales se transportan etiquetadas y los trunks tienen listas explícitas de VLAN permitidas. Se conservará evidencia de la configuración real y no se introducirá VLAN999 u otro cambio sin necesidad técnica demostrada.

### Criterio de congelación

La revisión no ha identificado, con la información actualmente validada, un error técnico demostrado que obligue a rediseñar el laboratorio. La campaña P01-P19 ha quedado completada; cualquier revisión posterior será editorial o de coherencia documental, no una ampliación automática del laboratorio. Cualquier discrepancia se tratará una a una: error demostrado → corregir; limitación → documentar; mejora opcional → evaluar; Ciberseguridad/Telemática → reservar; recomendación genérica sin impacto → descartar.

Esta revisión se conserva como **control de calidad y preparación de defensa**, no como fuente académica. Las afirmaciones de la memoria deberán apoyarse en configuración/evidencia propia y, cuando corresponda, documentación oficial o bibliografía verificable.


## Conservación del laboratorio virtualizado y caducidad de Windows Server

- **Windows Server:** la licencia/evaluación utilizada en SRV-DC01 tiene una caducidad estimada de **173 días desde el 9 de octubre de 2026**, es decir, aproximadamente el **31 de marzo de 2027**. Esta fecha debe revisarse antes del cierre/defensa para evitar que la caducidad impida reproducir las pruebas.
- **Copia de preservación:** antes de la caducidad se realizará una copia de conservación del estado final del laboratorio. En VMware se valorará conservar una copia completa de las VM y, como apoyo operativo, un snapshot del estado final validado. El snapshot no sustituirá a una copia independiente de las máquinas virtuales.
- **Google Drive:** se prevé mantener una copia de las VM del laboratorio en Google Drive como material complementario para revisión/reproducción, siempre que las condiciones de licencia de cada sistema permitan su redistribución. GitHub continuará almacenando documentación, configuraciones saneadas y evidencias, no las VM completas.
- **Saneamiento y licencias:** antes de compartir una VM se revisarán credenciales, claves privadas, secretos de WireGuard, tokens y cualquier otro dato sensible. También se comprobarán las condiciones de redistribución de Windows Server, Aruba y del resto de imágenes/software empleados. Si una licencia no permite compartir una VM, se conservará para uso propio y se facilitarán únicamente la configuración y el procedimiento de reconstrucción permitidos.
- **P19 / reproducibilidad:** comprobar antes del cierre que existen configuraciones finales saneadas de OPNsense y Aruba, documentación de versiones y redes VMware, y una estrategia de conservación que permita reconstruir el entorno aunque la evaluación de Windows Server haya expirado.


### P16 — cierre PARCIAL (2026-10-12)

Se verificaron WEB01/HTTPS, acceso desde red autorizada, DNAT `WAN_BACKUP:443 → 192.168.100.10:443`, PASS de firewall, llegada del SYN a WEB01 (`SYN-RECV`) y aislamiento DMZ hacia los destinos internos probados. El three-way handshake desde el cliente externo simulado no se completó. Se documenta como limitación experimental de la topología WAN simulada, sin afirmar una causa exacta no capturada extremo a extremo.

### P17 — cierre PASS (2026-10-12)

PC-VPN-01 estableció WireGuard como `10.10.100.2/32` con DNS `10.10.100.1`, full tunnel, handshake reciente y tráfico bidireccional. FS01:445 resultó permitido; DC01:53 y Gestión:443 bloqueados; `google.com:443` resultó accesible mediante la interfaz VPN. Live View correlacionó SMB con `VPN_SMB` y DNS/Internet con `VPN_INTERNET`; la política conserva `VPN_SMB` → `VPN_BLOQ_REDES` → `VPN_INTERNET`. Evidencias: `P17_EV01_identidad_estado_wireguard_01.png`, `P17_EV02_acceso_smb_vpn_01.png`, `P17_EV03_bloqueo_redes_vpn_01.png`, `P17_EV04_internet_dns_vpn.png`, `P17_EV05_politica_firewall_wireguard.png`, `P17_EV06_Live View.png`.


### P18 — cierre PASS (2026-10-12)

`WAN_FAILOVER` mostró `WAN_DHCP` Tier 1 y `WAN_BACKUP_DHCP` Tier 2. PC-IT presentó IP pública `2.155.114.153` y HTTPS operativo en estado normal. Tras la caída controlada de WAN principal, Tier 1 apareció caído, Tier 2 permaneció disponible, la IP pública cambió a `77.211.5.162` y DNS/HTTPS siguieron operativos. Tras recuperar WAN principal, ambos miembros volvieron a estar disponibles y la IP pública regresó a `2.155.114.153`, con DNS/HTTPS operativos. P18 se cierra como **PASS**. No se asigna tiempo de recuperación al no haberse medido reproduciblemente ni se afirma continuidad transparente de WireGuard durante la conmutación.

Evidencias: `P18_EV01_gateways_estado_inicial.png`, `P18_EV02_grupo_gateway_failover.png`, `P18_EV03_conectividad_wan_principal.png`, `P18_EV04_failover_wan_principal_caida.png`, `P18_EV05_conectividad_wan_backup.png`, `P18_EV06_failback_wan_principal_recuperada.png`, `P18_EV07_conectividad_tras_failback.png`.


### P19 — cierre PASS (2026-10-12)

Se documentó el inventario final de VMware Workstation Pro 26H1 y las redes VMnet8 NAT, WAN_BACKUP bridged y `TRUNK-FW-SWCPD`. FW-CPD quedó trazado desde sus vNIC VMware hasta em0-em3, wg0 y las VLAN10-100. Se registraron versión y mecanismo de backup de OPNsense. Los cuatro AOS-CX guardaron configuración mediante `write memory` y SW-CPD mostró su configuración persistente mediante `show startup-config`. P19 se cierra como **PASS**. Los secretos del backup de OPNsense quedan fuera de Git salvo copia saneada.

Con P19 se da por finalizada la campaña: **P01-P15 PASS; P16 PARCIAL; P17-P19 PASS**.
