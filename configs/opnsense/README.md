# OPNsense

Configuración reproducible y saneada del firewall principal del laboratorio.

## Estado final validado

- OPNsense 26.7.x amd64.
- `em0`: WAN principal mediante VMnet8/DHCP.
- `em1`: red auxiliar `192.168.29.2/24`.
- `em2`: trunk 802.1Q `TRUNK-FW-SWCPD`.
- `em3`: WAN_BACKUP/DHCP.
- `wg0`: VPN_REMOTA `10.10.100.1/24`.
- VLAN10-100 según la arquitectura documentada.
- DHCP en WIFI_CORP (VLAN80) y WIFI_PUBLICA (VLAN90).
- WireGuard UDP/51820.
- Grupo WAN_FAILOVER con WAN principal Tier 1 y WAN_BACKUP Tier 2.

## Seguridad

El XML real exportado al cierre de P19 se conserva fuera de Git mientras pueda contener claves privadas, hashes, credenciales u otros secretos. Si se incorpora una exportación, deberá ser una copia saneada.

La fuente canónica para reconstrucción es `docs/implementacion/GUIA-REPRODUCCION-LABORATORIO.md` y la política validada se describe en `docs/implementacion/segmentacion-firewall-opnsense.md`.
