# Plan de pruebas P01-P19

La definición canónica de la campaña experimental se mantiene en:

- `docs/evidencias/plan-demostraciones-P01-P19.md`
- `docs/evidencias/registro-evidencias.md`
- `docs/pruebas/resultados.csv`

La versión inicial de este archivo contenía una numeración P01-P19 anterior a la estabilización del laboratorio. Para evitar dos significados distintos para un mismo identificador, queda sustituida por la batería final.

## Batería final

| ID | Demostración |
|---|---|
| P01 | Topología e inventario lógico |
| P02 | Existencia y segmentación de VLAN |
| P03 | Trunk OPNsense ↔ SW-CPD |
| P04 | Trunks SW-CPD ↔ switches de planta |
| P05 | Gestión mediante VLAN70 |
| P06 | DHCP WIFI_CORP y WIFI_PUBLICA |
| P07 | Active Directory y DNS |
| P08 | Integración de Debian con Active Directory |
| P09 | Samba: acceso autorizado |
| P10 | Samba: denegación/permisos |
| P11 | Administración autorizada de servidores |
| P12 | Default-deny inter-VLAN |
| P13 | Impresión segmentada |
| P14 | WIFI_PUBLICA aislada |
| P15 | WIFI_CORP y servicios autorizados |
| P16 | DMZ: HTTP/HTTPS y aislamiento |
| P17 | WireGuard y mínimo privilegio |
| P18 | Failover/failback WAN |
| P19 | Persistencia y reproducibilidad |

Cada ejecución debe registrar RQ/H relacionada, condiciones, origen, destino, procedimiento, resultado esperado, resultado observado, cumplimiento y evidencia.


## Estado de ejecución a 2026-10-12

P01-P15 se encuentran cerradas con resultado PASS. P16 queda cerrada como PARCIAL por una limitación experimental documentada. P17, P18 y P19 quedan cerradas con resultado PASS. La campaña P01-P19 queda finalizada: P01-P15 PASS, P16 PARCIAL, P17-P19 PASS.

P14 validó PC-WIFI-PUBLICO en `192.168.90.50/24`, con gateway y DNS `192.168.90.1`. Tras corregir la precedencia de la regla DNS documentada en INC-10, el cliente resolvió `google.com` mediante OPNsense, estableció HTTPS a Internet y navegó correctamente. Se verificó además el aislamiento: DC01 `192.168.50.10:53`, FS01 `192.168.50.11:445`, SW-CPD `192.168.70.10:443` y WEB01 `192.168.100.10:443` resultaron inaccesibles; el intento HTTPS a WEB01 desde navegador terminó en timeout.

Para P07-P13 se consolidaron los siguientes criterios:
- P07 usa DNS/SRV, puertos funcionales de AD y localización del DC; ICMP no es requisito.
- P08 exige integración real de SRV-FS01 con AD, no solo conectividad.
- P09/P10 separan acceso de red SMB de autorización del recurso.
- P11/P12 comparan origen administrativo autorizado frente a origen no autorizado; PC-IT y PC-Urbanismo comparten VLAN30, por lo que la diferencia observada no depende únicamente de la VLAN.
- P13 valida el servicio de impresión de extremo a extremo: PC-IT (VLAN30) → IPP/TCP 631 → PRN-01 (VLAN60) → CUPS/CUPS-PDF. La cola `PDF` procesó un trabajo de `informatica.TFG` y generó el PDF correspondiente. TCP/9100 no se usa porque PRN-01 no tiene servicio escuchando en ese puerto.

P15 validó WIFI_CORP desde `192.168.80.50/24`: resolución corporativa mediante DC01 y externa mediante OPNsense, SMB a FS01, IPP/CUPS a PRN-01, acceso HTTPS a WEB01/DMZ e Internet; el acceso a gestión SW-CPD:443 quedó bloqueado. El acceso web a CUPS confirmó funcionalmente el servicio de impresión. La solicitud de credenciales Samba desde un cliente no unido al dominio no se considera evidencia de autenticación completada; la autorización Samba permanece demostrada por P09/P10.

Los resultados observados y las referencias de evidencia se mantienen en `docs/pruebas/resultados.csv` y `docs/evidencias/registro-evidencias.md`.


## Cierre P16 — DMZ (2026-10-12)

P16 se cierra como **PARCIAL**. Se verificaron WEB01 `192.168.100.10/24`, Apache en TCP/80 y TCP/443, el acceso HTTPS desde una red interna expresamente autorizada, el DNAT `WAN_BACKUP:443 → 192.168.100.10:443`, el paso permitido por OPNsense y la llegada del SYN a WEB01, observada como `SYN-RECV`. También se validó el aislamiento de la DMZ hacia SRV-DC01, SRV-FS01 y Gestión.

No se consiguió completar el three-way handshake TCP desde el cliente externo simulado. El resultado se atribuye a una **limitación del entorno experimental/topología WAN simulada**, sin afirmar una causa exacta del camino de retorno al no haberse capturado el SYN-ACK extremo a extremo. Para una reproducción completa sería necesario un segmento externo con separación L3 más fiel, por ejemplo mediante un router externo físico o virtual. Se decide no introducir esa complejidad únicamente para forzar un PASS ni alterar la arquitectura estable ya validada.

Evidencias a conservar: `P16_EV01_identidad_servicios_web01.png`, `P16_EV02_aislamiento_dmz_red_interna.png`, `P16_EV03_acceso_https_web01_desde_red_autorizada.png`, `P16_EV04_dnat_https_web01_firewall.png` y `P16_DIAG01_web01_syn_recv_dnat_https.png`.


## Cierre P17 — WireGuard y mínimo privilegio (2026-10-12)

P17 se cierra como **PASS**. PC-VPN-01 estableció el túnel WireGuard con dirección `10.10.100.2/32`, DNS `10.10.100.1`, `AllowedIPs 0.0.0.0/0, ::/0`, handshake reciente y transferencia bidireccional. El servicio autorizado SMB hacia SRV-FS01 `192.168.50.11:445` devolvió `TcpTestSucceeded: True`. Los accesos a SRV-DC01 `192.168.50.10:53` y Gestión `192.168.70.10:443` devolvieron `False`, conforme a la política de mínimo privilegio. `google.com` resolvió mediante `10.10.100.1` tras un timeout inicial del resolvedor y HTTPS a `google.com:443` devolvió `True` usando `InterfaceAlias VPN` y origen `10.10.100.2`. Live View confirmó el flujo SMB bajo `VPN_SMB` y el tráfico DNS/Internet bajo `VPN_INTERNET`. La política observada mantiene el orden `VPN_SMB` → `VPN_BLOQ_REDES` → `VPN_INTERNET`.

Evidencias finales: `P17_EV01_identidad_estado_wireguard_01.png` (estado del túnel), `P17_EV02_acceso_smb_vpn_01.png` (SMB autorizado), `P17_EV03_bloqueo_redes_vpn_01.png` (DC01 y Gestión bloqueados), `P17_EV04_internet_dns_vpn.png` (DNS e Internet por VPN), `P17_EV05_politica_firewall_wireguard.png` (reglas) y `P17_EV06_Live View.png` (correlación de tráfico y reglas). La captura previa de SMB con resultado `False`, obtenida mientras FS01 no estaba disponible, no se usa como evidencia final ni se registra como incidencia.


## Cierre P18 — Failover/failback WAN (2026-10-12)

P18 se cierra como **PASS**. `WAN_FAILOVER` se verificó con `WAN_DHCP` Tier 1, `WAN_BACKUP_DHCP` Tier 2 y disparo por miembro caído. En estado normal PC-IT (`192.168.30.10`) mantuvo DNS, HTTPS e IP pública `2.155.114.153`. Tras la caída controlada de la WAN principal, Tier 1 apareció caído, Tier 2 permaneció operativo y la IP pública cambió a `77.211.5.162`, manteniéndose DNS y HTTPS. Al recuperar WAN principal, ambos miembros volvieron a estar disponibles y la IP pública regresó a `2.155.114.153`, con DNS y HTTPS operativos.

No se registra tiempo de conmutación/recuperación porque no se midió de forma reproducible. P18 demuestra continuidad básica de salida y failback automático al Tier 1; no demuestra continuidad transparente de sesiones WireGuard establecidas.

Evidencias: `P18_EV01_gateways_estado_inicial.png`, `P18_EV02_grupo_gateway_failover.png`, `P18_EV03_conectividad_wan_principal.png`, `P18_EV04_failover_wan_principal_caida.png`, `P18_EV05_conectividad_wan_backup.png`, `P18_EV06_failback_wan_principal_recuperada.png` y `P18_EV07_conectividad_tras_failback.png`.


## Cierre P19 — Persistencia y reproducibilidad (2026-10-12)

P19 se cierra como **PASS**. Se documentaron el inventario final de VMware Workstation Pro 26H1, VMnet8 NAT, WAN_BACKUP bridged, el LAN Segment `TRUNK-FW-SWCPD`, los cuatro adaptadores de FW-CPD, la correspondencia em0-em3, wg0 y VLAN10-100. Se obtuvieron evidencias de versión y backup/exportación de OPNsense. En los cuatro switches AOS-CX se ejecutó `write memory` y se contrastaron `running-config` y `startup-config`, sin diferencias relevantes en la configuración documentada.

El XML completo de OPNsense no se versiona sin saneado cuando contiene secretos. La reproducibilidad se refiere al escenario virtual documentado y no garantiza direcciones DHCP externas idénticas en otro anfitrión.

Evidencias principales: `P19_EV01_inventario_vmware_laboratorio.png`, `P19_EV02_redes_vmware_vmnet.png`, `P19_EV03_adaptadores_vmware_opnsense.png`, `P19_EV04_asignacion_interfaces_opnsense.png`, `P19_EV05_vlans_opnsense.png`, capturas de persistencia de los cuatro switches, versión y backup de OPNsense, y evidencias finales de servidores y clientes representativos.
