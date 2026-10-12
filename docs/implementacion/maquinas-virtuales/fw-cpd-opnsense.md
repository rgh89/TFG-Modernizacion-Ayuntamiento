# FW-CPD — OPNsense

## Función
Firewall principal del laboratorio, gateway de las VLAN, punto de aplicación de la política inter-VLAN, terminación WireGuard y gestión del failover WAN.

## Plataforma
- VMware Workstation Pro 26H1.
- OPNsense Community Edition 26.7, amd64.
- 2 vCPU, 4 GB RAM y 20 GB de disco.

## Interfaces finales
- `em0`: WAN principal sobre VMnet8. Durante la validación: 172.16.250.138/24, gateway 172.16.250.2.
- `em1`: red auxiliar del laboratorio. No forma parte de la segmentación municipal.
- `em2`: trunk 802.1Q hacia SW-CPD mediante el LAN Segment `TRUNK-FW-SWCPD`; padre de las VLAN.
- `em3`: WAN_BACKUP sobre la red VMware `WAN_BACKUP`, en puente con el adaptador Wi-Fi Realtek RTL8188EU del anfitrión. Durante la validación: 10.99.28.218/24, gateway 10.99.28.217.

## Segmentación
Sobre `em2` se implementan VLAN 10,20,30,40,50,60,70,80,90 y 100. OPNsense utiliza la dirección .1/24 como gateway de cada red. DHCP se presta únicamente a WIFI_CORP (VLAN80) y WIFI_PUBLICA (VLAN90).

## Servicios de red
- Routing inter-VLAN y política default-deny.
- Unbound DNS, incluido servicio a VLAN100 DMZ.
- WireGuard `VPN_REMOTA`, túnel 10.10.100.0/24, UDP/51820.
- Grupo `WAN_FAILOVER`: WAN principal Tier 1 y WAN_BACKUP Tier 2.

## Estado
Implementación funcional cerrada. WireGuard, DNS de DMZ, acceso HTTP/HTTPS a WEB01 y failover/failback WAN han sido validados. Los resultados definitivos se consolidan mediante la campaña P01-P19.

No se documentan secretos criptográficos ni credenciales.


## Persistencia y recuperación

P19 verificó la asignación final de interfaces y VLAN directamente en OPNsense y la disponibilidad del mecanismo de exportación de configuración. Se generó/conservó una copia de seguridad final para recuperación del laboratorio. El XML completo no debe publicarse en Git si contiene claves WireGuard, credenciales, hashes u otros secretos; para versionado se utilizará únicamente una copia saneada.
