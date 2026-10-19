# Guía de reproducción del laboratorio

## 1. Objetivo

Esta guía resume los elementos mínimos necesarios para reconstruir el escenario virtual validado en P01-P19. Complementa la memoria y la documentación de implementación; no sustituye los documentos específicos de firewall, switching, servicios o pruebas.

## 2. Plataforma y versiones observadas

- VMware Workstation Pro 26H1.
- OPNsense 26.7.x amd64.
- Aruba AOS-CX Switch Simulator 10.18.0001.
- SRV-DC01: Windows Server 2022, AD DS y DNS.
- SRV-FS01: Debian 13, Samba/Winbind.
- SRV-WEB01: Debian 13, Apache.
- PRN-01: Debian 13, CUPS.
- Clientes Windows representativos para VLAN cableadas, Wi-Fi y WireGuard.

## 3. Redes VMware

| Red | Tipo | Uso |
|---|---|---|
| VMnet8 | NAT, 172.16.250.0/24 | WAN principal de OPNsense |
| VMnet1 | auxiliar | red OOB/auxiliar del laboratorio |
| TRUNK-FW-SWCPD | LAN Segment | trunk 802.1Q FW-CPD ↔ SW-CPD |
| WAN_BACKUP | Bridged | WAN de respaldo sobre adaptador Wi-Fi físico |
| TRUNK-SWCPD-SWPBJ | LAN Segment | SW-CPD ↔ SW-PBJ |
| TRUNK-SWCPD-SWP1 | LAN Segment | SW-CPD ↔ SW-P1 |
| TRUNK-SWCPD-SWP2 | LAN Segment | SW-CPD ↔ SW-P2 |

Los segmentos de impresora deben permanecer separados por planta para evitar reproducir el bucle L2 documentado en INC-01.

## 4. FW-CPD / OPNsense

| Interfaz | Uso |
|---|---|
| em0 | WAN principal / VMnet8 / DHCP |
| em1 | LAN auxiliar / 192.168.29.2/24 |
| em2 | padre del trunk VLAN10-100 |
| em3 | WAN_BACKUP / DHCP |
| wg0 | VPN_REMOTA / 10.10.100.1/24 |

VLAN y gateways:

| VLAN | Nombre | Red / gateway |
|---:|---|---|
| 10 | PLANTA_BAJA | 192.168.10.0/24 — .1 |
| 20 | PLANTA_1 | 192.168.20.0/24 — .1 |
| 30 | PLANTA_2 | 192.168.30.0/24 — .1 |
| 40 | POLICIA | 192.168.40.0/24 — .1 |
| 50 | SERVIDORES | 192.168.50.0/24 — .1 |
| 60 | IMPRESORAS | 192.168.60.0/24 — .1 |
| 70 | GESTION | 192.168.70.0/24 — .1 |
| 80 | WIFI_CORP | 192.168.80.0/24 — .1 |
| 90 | WIFI_PUBLICA | 192.168.90.0/24 — .1 |
| 100 | DMZ | 192.168.100.0/24 — .1 |

DHCP se utiliza en VLAN80 y VLAN90. WireGuard usa UDP/51820. El backup XML final de OPNsense debe conservarse de forma privada si contiene secretos; no se publica sin saneado.

## 5. Switching

Gestión:
- SW-CPD: 192.168.70.10.
- SW-PBJ: 192.168.70.11.
- SW-P1: 192.168.70.12.
- SW-P2: 192.168.70.13.

Distribución validada:
- SW-PBJ: VLAN 10, 40, 60, 70, 80 y 90.
- SW-P1: VLAN 20, 60, 70, 80 y 90.
- SW-P2: VLAN 30, 60, 70, 80 y 90.
- SW-CPD concentra los trunks, VLAN50 de servidores y VLAN100 de DMZ.

Las configuraciones utilizadas durante el laboratorio se guardaron de forma persistente mediante las opciones disponibles en la interfaz de administración de AOS-CX. No se exige disponer de capturas de comandos `write memory` para considerar reproducible el escenario.

## 6. Servicios y extremos representativos

| Equipo | IP | Función |
|---|---|---|
| SRV-DC01 | 192.168.50.10 | AD DS / DNS |
| SRV-FS01 | 192.168.50.11 | Samba integrado en dominio |
| SRV-WEB01 | 192.168.100.10 | Apache HTTP/HTTPS |
| PRN-01 | 192.168.60.10 | CUPS/IPP |
| PC-IT-01 | 192.168.30.10 | administración autorizada |
| PC-POL-01 | 192.168.40.10 | cliente Policía |
| PC-WIFI-CORPORATIVO | 192.168.80.50 | cliente VLAN80 |
| PC-WIFI-PUBLICO | 192.168.90.50 | cliente VLAN90 |
| PC-VPN-01 | 10.10.100.2/32 | cliente WireGuard |

Durante P19, PC-VPN-01 presentó además 10.99.28.173/24 en la red externa observada.

## 7. Orden recomendado de reconstrucción

1. Crear VMnet/LAN Segments y comprobar que cada enlace virtual corresponde al diseño.
2. Desplegar FW-CPD y asignar em0-em3.
3. Crear VLAN10-100 sobre em2 y sus gateways.
4. Desplegar SW-CPD y los tres switches de planta; crear VLAN, access y trunks.
5. Guardar de forma persistente la configuración de los switches mediante la interfaz de administración.
6. Desplegar SRV-DC01 y configurar AD DS/DNS y el dominio `aytoriesgosa.local`.
7. Desplegar SRV-FS01, unirlo al dominio y configurar Samba.
8. Desplegar SRV-WEB01 en VLAN100 y Apache.
9. Desplegar PRN-01 y CUPS.
10. Preparar clientes cableados, Wi-Fi y WireGuard.
11. Aplicar la política de firewall documentada y el grupo WAN_FAILOVER.
12. Ejecutar P01-P19 según el plan de pruebas y registrar resultados/evidencias.

## 8. Criterios de verificación

La reconstrucción no exige que las WAN reciban las mismas direcciones DHCP o IP públicas observadas en la campaña original. Deben conservarse la estructura lógica, las VLAN, la política de comunicaciones, las funciones de los servicios y las condiciones de cada prueba.

Resultado final de la campaña original: **P01-P15 PASS, P16 PARCIAL, P17-P19 PASS**. En P16 se verificaron el funcionamiento local de SRV-WEB01 y el aislamiento de la DMZ, pero no se demostró de extremo a extremo la publicación HTTPS desde el cliente WAN simulado.

## 9. Secretos y artefactos excluidos

No versionar contraseñas, claves privadas WireGuard, PSK, hashes sensibles, licencias, ISO, OVA, discos VMDK ni un XML completo de OPNsense sin saneado. Las máquinas virtuales originales y las evidencias completas pueden mantenerse en almacenamiento externo privado como respaldo; no son requisito para clonar el repositorio.
