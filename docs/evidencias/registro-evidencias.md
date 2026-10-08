# Registro maestro de evidencias

> No marcar una evidencia como obtenida hasta disponer realmente de captura, salida, log o resultado.

| ID | Evidencia prevista | Estado | Uso |
|---|---|---|---|
| EV-01 | Topología general del laboratorio | Pendiente final | Arquitectura |
| EV-02 | VLAN creadas en SW-CPD | Pendiente captura final | Segmentación |
| EV-03 | Trunk OPNsense ↔ SW-CPD | Pendiente captura final | 802.1Q |
| EV-04 | Trunks SW-CPD ↔ plantas | Pendiente captura final | Switching |
| EV-05 | VLAN70 gestión | Validación técnica realizada; evidencia final pendiente | Gestión |
| EV-06 | DHCP WIFI_CORP | Validado; evidencia final pendiente | Servicios |
| EV-07 | DHCP WIFI_PUBLICA | Pendiente | Servicios |
| EV-08 | AD/DNS SRV-DC01 | Validado; evidencia final pendiente | Servicios |
| EV-09 | DNS directo/inverso | Validado; evidencia final pendiente | DNS |
| EV-10 | Debian unido al dominio | Validado; evidencia final pendiente | Integración |
| EV-11 | Resolución usuario/grupo AD en Debian | Validado; evidencia final pendiente | Identidad |
| EV-12 | Permisos de carpetas Linux | Configurados; evidencia final pendiente | Autorización |
| EV-13 | Samba permitido para usuario autorizado | Pendiente | Autorización |
| EV-14 | Samba denegado para usuario no autorizado | Pendiente | Autorización |
| EV-15 | Escritura y herencia de grupo Samba | Pendiente | Autorización |
| EV-16 | PC-IT → SSH SRV-FS01 | Pendiente cierre | Administración |
| EV-17 | Origen no autorizado → SSH SRV-FS01 bloqueado | Pendiente | Firewall |
| EV-18 | PC-IT → RDP/RSAT SRV-DC01 | Pendiente | Administración |
| EV-19 | Usuario normal → GESTION bloqueado | Pendiente | Firewall |
| EV-20 | WIFI_PUBLICA → redes internas bloqueado | Pendiente | Aislamiento |
| EV-21 | WIFI_PUBLICA → Internet permitido | Pendiente | Aislamiento |
| EV-22 | WIFI_CORP → DNS/SMB/impresión permitido | Pendiente final | Política |
| EV-23 | VLAN de usuario → impresora permitida | Pendiente | Impresión |
| EV-24 | Comunicación inter-VLAN no autorizada bloqueada | Pendiente | Default-deny |
| EV-25 | Log OPNsense de permiso/bloqueo | Pendiente | Trazabilidad |
| EV-26 | Persistencia tras reinicio | Pendiente | Reproducibilidad |
| EV-27 | Inventario NetBox | Pendiente | Documentación |
| EV-28 | Diagrama Packet Tracer coherente con diseño | Pendiente | Reproducibilidad |

## Criterio

Las pruebas finales P01-P19 deberán enlazarse con estas evidencias. No se usarán capturas decorativas: cada captura/log debe demostrar una afirmación concreta.


## Evidencias adicionales incorporadas durante la implementación

| ID | Evidencia | Estado | Uso |
|---|---|---|---|
| EV-29 | VLAN100 DMZ y SRV-WEB01 192.168.100.10 | Validación técnica realizada; captura final pendiente | DMZ |
| EV-30 | DMZ → VLAN50/VLAN70 bloqueado | Validado funcionalmente; log/captura final pendiente | Aislamiento |
| EV-31 | PC-IT → SRV-WEB01 HTTP/SSH | Validado funcionalmente | Administración/DMZ |
| EV-32 | WireGuard wg0, VPN_REMOTA y PC-VPN-01 | Configurado; prueba funcional pendiente | VPN |
| EV-33 | Política VPN: SMB FS01 permitido y resto IP_VLAN bloqueado | Configurada; prueba funcional pendiente | Mínimo privilegio |
| EV-34 | WAN_BACKUP 10.99.28.218/24 con salida a Internet | Validada | Disponibilidad |
| EV-35 | WAN1 caída: Tier 1 caído y Tier 2 activo | Obtenida en sesión; incorporar captura al repositorio cuando se disponga del archivo | Failover |
| EV-36 | Cambio de IP pública 2.155.114.153 → 31.4.242.104 durante failover | Validado | Failover |
| EV-37 | Recuperación de WAN1 y ambos tiers activos | Obtenida en sesión; incorporar captura al repositorio cuando se disponga del archivo | Failback |
| EV-38 | Retorno de IP pública a 2.155.114.153 | Validado | Failback |
| EV-39 | Incidencia RPC dinámico AD y rango 49152:65535 | Validación funcional realizada | AD/Firewall |
| EV-40 | Incidencia DNS Unbound en DMZ | Pendiente de resolución/cierre | DNS/DMZ |

### Wireshark

Wireshark se utilizará como herramienta de validación en un subconjunto representativo de pruebas, no como requisito para todas ellas. Se priorizarán capturas que permitan demostrar tráfico autorizado, bloqueos, protocolos relevantes, WireGuard cifrado y, si aporta información adicional, comportamiento durante el failover. Las capturas deberán asociarse a una afirmación concreta y evitar información sensible innecesaria.
