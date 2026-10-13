# Registro maestro de evidencias

> No marcar una evidencia como obtenida hasta disponer realmente de captura, salida, log o resultado.

| ID | Evidencia prevista | Estado | Uso |
|---|---|---|---|
| EV-01 | Topología general del laboratorio | Pendiente final | Arquitectura |
| EV-02 | VLAN creadas en SW-CPD | Pendiente captura final | Segmentación |
| EV-03 | Trunk OPNsense ↔ SW-CPD | Pendiente captura final | 802.1Q |
| EV-04 | Trunks SW-CPD ↔ plantas | Pendiente captura final | Switching |
| EV-05 | VLAN70 gestión | Obtenida: PC-IT autorizado a SW-CPD; Intervención y Urbanismo bloqueados hacia 192.168.70.10 | Gestión |
| EV-06 | DHCP WIFI_CORP | Obtenida: cliente 192.168.80.50/24 por DHCP y lease dinámico confirmado en Kea | Servicios |
| EV-07 | DHCP WIFI_PUBLICA | Obtenida: cliente 192.168.90.50/24 por DHCP y lease dinámico confirmado en Kea | Servicios |
| EV-08 | AD/DNS SRV-DC01 | Obtenida en P07: DNS/SRV y localización funcional del DC | Servicios |
| EV-09 | DNS y servicios AD | Obtenida en P07: resolución del dominio/SRV y TCP 53/88/389/445 | DNS/AD |
| EV-10 | Debian unido al dominio | Obtenida en P08: `net ads testjoin` OK, winbind/smbd activos | Integración |
| EV-11 | Resolución usuario/grupo AD en Debian | Obtenida en P08 mediante wbinfo/getent | Identidad |
| EV-12 | Permisos de carpetas Linux/Samba | Configuración observada mediante `testparm -s`; validación funcional en P09/P10 | Autorización |
| EV-13 | Samba permitido para usuario autorizado | Obtenida en P09: Policía accede, escribe y lee | Autorización |
| EV-14 | Samba denegado para usuario no autorizado | Obtenida en P10: Intervención alcanza 445 pero recibe acceso denegado | Autorización |
| EV-15 | Escritura/lectura Samba autorizada | Obtenida en P09 con fichero de prueba | Autorización |
| EV-16 | PC-IT → SSH SRV-FS01 | Obtenida en P11 | Administración |
| EV-17 | Origen no autorizado → SSH SRV-FS01 bloqueado | Obtenida en P12 desde PC-Urbanismo | Firewall |
| EV-18 | Administración autorizada de infraestructura/servidores | Obtenida en P11; no se fuerza RDP/RSAT como requisito adicional | Administración |
| EV-19 | Usuario normal → GESTION bloqueado | Obtenida en P12 desde PC-Urbanismo | Firewall |
| EV-20 | WIFI_PUBLICA → redes internas bloqueado | Obtenida en P14: DC01:53, FS01:445, SW-CPD:443 y WEB01:443 bloqueados; navegador a WEB01 termina en timeout | Aislamiento |
| EV-21 | WIFI_PUBLICA → Internet permitido | Obtenida en P14: DNS mediante 192.168.90.1, TCP/443 a Internet y navegación HTTPS validados | Aislamiento |
| EV-22 | WIFI_CORP → DNS/SMB/impresión permitido | Obtenida en P15: DC01:53, FS01:445 y PRN-01:631 permitidos; CUPS accesible funcionalmente; gestión SW-CPD:443 bloqueada; WEB01/DMZ:443 e Internet:443 permitidos | Política |
| EV-23 | VLAN de usuario → impresora permitida | Obtenida en P13: PC-IT → PRN-01 por IPP/TCP 631 y trabajo procesado | Impresión |
| EV-24 | Comunicación inter-VLAN no autorizada bloqueada | Obtenida en P12 para accesos administrativos desde Urbanismo | Default-deny |
| EV-25 | Log OPNsense de permiso/bloqueo | Parcial: logs observados durante P13; seleccionar captura final solo si aporta trazabilidad adicional | Trazabilidad |
| EV-26 | Persistencia de configuración | Obtenida en P19: `write memory` y contraste `running-config`/`startup-config` en los cuatro AOS-CX; backup XML final de OPNsense generado | Reproducibilidad |
| EV-27 | Inventario NetBox | Fuera de alcance del TFG de Informática; reservado como posible mejora/TFG de Ciberseguridad | Documentación |
| EV-28 | Diagrama Packet Tracer coherente con diseño | No requerido para cerrar P19; la reproducibilidad se apoya en VMware, documentación y evidencias reales del laboratorio | Reproducibilidad |

## Criterio

Las pruebas finales P01-P19 deberán enlazarse con estas evidencias. No se usarán capturas decorativas: cada captura/log debe demostrar una afirmación concreta.


## Evidencias adicionales incorporadas durante la implementación

| ID | Evidencia | Estado | Uso |
|---|---|---|---|
| EV-29 | VLAN100 DMZ y SRV-WEB01 192.168.100.10 | Validación técnica realizada; captura final pendiente | DMZ |
| EV-30 | DMZ → VLAN50/VLAN70 bloqueado | Validado funcionalmente; log/captura final pendiente | Aislamiento |
| EV-31 | Redes corporativas → SRV-WEB01 HTTP/HTTPS | Validado funcionalmente; evidencia final pendiente | Administración/DMZ |
| EV-32 | WireGuard wg0, VPN_REMOTA y PC-VPN-01 | Validado: handshake y transferencia bidireccional | VPN |
| EV-33 | Política VPN: SMB FS01 permitido y resto IP_VLAN bloqueado | Validado: SMB a FS01 permitido; gestión y DC bloqueados | Mínimo privilegio |
| EV-34 | WAN_BACKUP 10.99.28.218/24 con salida a Internet | Validada | Disponibilidad |
| EV-35 | WAN1 caída: Tier 1 caído y Tier 2 activo | Obtenida en sesión; incorporar captura al repositorio cuando se disponga del archivo | Failover |
| EV-36 | Cambio de IP pública 2.155.114.153 → 77.211.5.162 durante failover | Validado | Failover |
| EV-37 | Recuperación de WAN1 y ambos tiers activos | Obtenida en sesión; incorporar captura al repositorio cuando se disponga del archivo | Failback |
| EV-38 | Retorno de IP pública a 2.155.114.153 | Validado | Failback |
| EV-39 | Incidencia RPC dinámico AD y rango 49152:65535 | Validación funcional realizada | AD/Firewall |
| EV-40 | Incidencia DNS Unbound en DMZ | Resuelta: Query Forwarding y resolución desde SRV-WEB01 validados | DNS/DMZ |
| EV-41 | WireGuard: handshake y bytes recibidos/enviados | Validado en cliente | VPN |
| EV-42 | PC-VPN → SRV-FS01 TCP/445 | Validado: conexión TCP positiva | VPN/SMB |
| EV-43 | PC-VPN → SW-CPD VLAN70 TCP/443 | Validado: conexión rechazada/no disponible | Aislamiento VPN |
| EV-44 | PC-VPN → SRV-DC01 TCP/445 | Validado: conexión rechazada/no disponible | Mínimo privilegio |
| EV-45 | PC-VPN → Internet con túnel activo | Validado mediante respuesta ICMP a 8.8.8.8 | VPN/Internet |
| EV-46 | Corrección del gateway de SRV-FS01 a 192.168.50.1 | Validado por recuperación de SMB desde VPN | Routing |
| EV-47 | Unbound escucha en 192.168.100.1:53 UDP/TCP | Validado con sockstat | DNS/DMZ |
| EV-48 | Unbound antes/después de Query Forwarding | Validado: SERVFAIL a NOERROR | DNS/DMZ |
| EV-49 | SRV-WEB01 resuelve google.com mediante 192.168.100.1 | Validado con getent hosts | DNS/DMZ |

### Wireshark

Wireshark se utilizará como herramienta de validación en un subconjunto representativo de pruebas, no como requisito para todas ellas. Se priorizarán capturas que permitan demostrar tráfico autorizado, bloqueos, protocolos relevantes, WireGuard cifrado y, si aporta información adicional, comportamiento durante el failover. Las capturas deberán asociarse a una afirmación concreta y evitar información sensible innecesaria.


## Evidencias de cierre incorporadas al plan final

| ID | Evidencia | Estado | Uso |
|---|---|---|---|
| EV-50 | SRV-WEB01 escucha y responde por HTTPS/443 | Validado | DMZ/HTTPS |
| EV-51 | PC-IT → SRV-WEB01 HTTPS | Validado en navegador; certificado autofirmado de laboratorio | DMZ/HTTPS |
| EV-52 | VLAN100 incluida en IP_VLAN | Validado | Política inter-VLAN |
| EV-53 | Tráfico a VLAN100 deja de usar policy-routing WAN y queda sujeto al default-deny | Validado mediante Live View | Firewall |
| EV-54 | Floating Rule de acceso web desde redes corporativas a SRV-WEB01 | Validada | Política DMZ |

La guía de ejecución, nombres de archivo y ubicación de cada evidencia se mantiene en `docs/evidencias/plan-demostraciones-P01-P19.md`.


## Incidencias con valor documental

| ID | Incidencia | Estado | Evidencia/uso |
|---|---|---|---|
| INC-01 | Bucle L2 por LAN Segment compartido entre interfaces de impresora de SW-PB/SW-P1/SW-P2; STP estaba deshabilitado y LLDP reveló vecinos cruzados no previstos | Corregida separando IMPRESORA_PB, IMPRESORA_P1 e IMPRESORA_P2; topología LLDP normalizada | Documentar síntoma, diagnóstico, corrección y validación; no presentar STP como corrección aplicada |
| INC-10 | Durante P14, las consultas UDP/53 de PC-WIFI-PUBLICO 192.168.90.50 hacia 192.168.90.1 coincidían con `WIFI_PUBLICA BLOQ_IP VLAN` y eran bloqueadas | Resuelta: se priorizó el permiso DNS al propio firewall antes del bloqueo general; resolución posterior validada | `INC09_EV01_dns_wifi_publica_bloqueado_firewall.png` y `INC09_EV02_dns_wifi_publica_permitido.png` conservan el nombre físico recibido; documentalmente la incidencia se normaliza como INC-10 para evitar colisión con INC-09 |


## Evidencias formales P07-P13

- **P07:** configuración DNS de PC-POL-01, resolución del dominio y SRV LDAP, identidad de dominio, TCP 53/88/389/445 y `nltest /dsgetdc`. El ICMP bloqueado hacia DC01 no se usa como evidencia positiva.
- **P08:** `net ads testjoin` = `Join is OK`; winbind/smbd activos; `wbinfo --ping-dc`, usuarios/grupos, `getent` y `net ads info` confirman integración de SRV-FS01 con AYTORIESGOSA.LOCAL.
- **P09:** configuración Samba ADS y acceso de `aytoriesgosa\\policia.tfg` a `\\192.168.50.11\\Policia`, con creación y lectura del fichero de prueba.
- **P10:** `aytoriesgosa\\intervencion.tfg` mantiene TCP/445 hacia FS01, pero obtiene acceso denegado al recurso `Policia` y al fichero de P09.
- **P11:** PC-IT 192.168.30.10 valida administración autorizada: OPNsense TCP/80, SW-CPD TCP/443, FS01 SSH/SMB y WEB01 SSH/HTTPS; SSH funcional a FS01 y WEB01.
- **P12:** PC-Urbanismo 192.168.30.20, en la misma VLAN30 que PC-IT, no alcanza los servicios administrativos probados (OPNsense 80, SW-CPD 443, FS01 22, WEB01 22), pero sí FS01 TCP/445. Demuestra autorización por origen/servicio y no por mera pertenencia a VLAN30.
- **P13:** `P13_EV01_identidad_pcit.png`; `P13_EV01_prn01_cups_servicio_impresion.png`; `P13_EV02_conectividad_pcit_prn01_ipp.png`; `P13_EV03a_impresora_instalada_pcit.png`; `P13_EV03b_acceso_cups_desde_pcit.png`; `P13_EV04_trabajo_pcit_procesado_prn01.png`. PRN-01 es Debian 192.168.60.10/VLAN60, CUPS escucha en TCP/631 y publica la cola `PDF` mediante CUPS-PDF. PC-IT instala la cola IPP y el trabajo `PDF-4` de `informatica.TFG` genera el fichero `job_4.pdf`. TCP/9100 devuelve conexión fallida porque PRN-01 no tiene servicio escuchando en ese puerto; no se atribuye ese resultado al firewall.


## Evidencias formales P14

- **P14 — PASS:** `P14_EV01_identidad_wifi_publica.png` acredita PC-WIFI-PUBLICO en 192.168.90.50/24 con gateway 192.168.90.1; `P14_EV02_dns_internet_wifi_publica.png` demuestra resolución de google.com mediante 192.168.90.1 y TCP/443 a Internet; `P14_EV03_bloqueo_redes_internas_01.png` y `_02.png` demuestran bloqueo hacia DC01, FS01 y SW-CPD; `P14_EV04_bloqueo_dmz_wifi_publica.png` y `P14_EV06_bloqueo_web_dmz_navegador.png` demuestran bloqueo de WEB01; `P14_EV05_navegacion_internet_wifi_publica.png` acredita navegación pública real. La incidencia DNS previa queda asociada a INC-10.


## Evidencias formales P15

- **P15 — PASS:** `P15_EV01_identidad_wifi_corporativa.png` acredita PC-WIFI-CORPORATIVO en 192.168.80.50/24; `P15_EV02_dns_corporativo_wifi.png` demuestra resolución de `aytoriesgosa.local` mediante SRV-DC01 y resolución externa mediante 192.168.80.1, además de DC01:53 permitido; `P15_EV03_servicios_corporativos_wifi.png` demuestra FS01:445 y PRN-01:631 permitidos; `P15_EV04_bloqueo_gestion_wifi.png` demuestra SW-CPD:443 bloqueado; `P15_EV05_dmz_wifi_corporativa.png` demuestra WEB01/DMZ:443 permitido; `P15_EV06_internet_wifi_corporativa.png` demuestra HTTPS a Internet; `P15_EV08_acceso_cups_wifi_corporativa.png` demuestra acceso funcional a CUPS. La captura de solicitud de credenciales Samba desde un cliente no unido al dominio no se utiliza como prueba de autenticación completada.


### Cierre de evidencias P16-P17 — 2026-10-12

P16 queda cerrada como **PARCIAL** por limitación experimental de la topología WAN simulada. Se conservan como evidencia WEB01/HTTPS, aislamiento DMZ, acceso autorizado, DNAT/PASS y `SYN-RECV`. No se afirma una causa exacta del retorno no capturada extremo a extremo.

P17 queda cerrada con **PASS**. Las evidencias muestran túnel WireGuard activo, `10.10.100.2/32`, DNS `10.10.100.1`, handshake y tráfico; SMB a FS01:445 permitido; DC01:53 y Gestión:443 bloqueados; DNS e Internet HTTPS por la VPN; política de firewall y Live View. La captura de SMB fallida tomada con FS01 no disponible se descarta como evidencia final y no constituye incidencia.


### Cierre de evidencias P18 — 2026-10-12

P18 constituye la prueba principal de **RQ4/H4** sobre disponibilidad de la conectividad exterior mediante Multi-WAN y queda cerrada con **PASS**. Evidencias finales: `P18_EV01_gateways_estado_inicial.png`; `P18_EV02_grupo_gateway_failover.png`; `P18_EV03_conectividad_wan_principal.png`; `P18_EV04_failover_wan_principal_caida.png`; `P18_EV05_conectividad_wan_backup.png`; `P18_EV06_failback_wan_principal_recuperada.png`; `P18_EV07_conectividad_tras_failback.png`. Las capturas adicionales de gateways durante caída y recuperación se conservan como complementarias.

Secuencia observada: `2.155.114.153` (WAN principal) → `77.211.5.162` (WAN_BACKUP durante caída de Tier 1) → `2.155.114.153` (failback). DNS y HTTPS permanecieron operativos. No se documenta tiempo de recuperación por no haberse medido de forma reproducible.


### Cierre de evidencias P19 — 2026-10-12

P19 queda cerrada con **PASS**. Evidencias: `P19_EV01_inventario_vmware_laboratorio.png`; `P19_EV02_redes_vmware_vmnet.png`; `P19_EV03_adaptadores_vmware_opnsense.png`; `P19_EV04_asignacion_interfaces_opnsense.png`; `P19_EV05_vlans_opnsense.png`; capturas de `write memory` de SW-CPD, SW-PBJ, SW-P1 y SW-P2; `P19_EV07_version_opnsense.png`; `P19_EV08_backup_configuracion_opnsense.png`; `P19_EV09_startup_config_sw_cpd.png`.

El backup completo de OPNsense se conserva fuera del repositorio si contiene secretos. Para Git solo se utilizarán exports saneados. La campaña P01-P19 queda finalizada con P01-P15 PASS, P16 PARCIAL y P17-P19 PASS.


## Inventario final de evidencias P19

Además de las evidencias iniciales de VMware, OPNsense y persistencia, P19 incorpora capturas finales de los cuatro switches (estado, interfaces/trunks, VLAN y configuración persistente), SRV-DC01 (red y roles AD DS/DNS), SRV-FS01 (red, Samba activo y unión al dominio), SRV-WEB01 (red y Apache TCP/80-443), PRN-01 (red y CUPS TCP/631) y los clientes representativos PC-IT-01, PC-POL-01, PC-WIFI-CORPORATIVO, PC-WIFI-PUBLICO y PC-VPN-01.

La persistencia se considera demostrada mediante `write memory` y contraste entre `running-config` y `startup-config` en los cuatro AOS-CX, junto con la exportación real del XML de OPNsense. No se fuerza un reinicio global del laboratorio únicamente para obtener una captura adicional. El XML completo no debe subirse al repositorio sin saneado de secretos.
