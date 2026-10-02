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
