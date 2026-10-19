# Entorno de laboratorio

## Plataforma

El laboratorio se ejecuta sobre VMware Workstation Pro en un equipo anfitrión con Windows 11 Pro y 32 GB de memoria RAM.

Herramientas principales:
- VMware Workstation Pro 26H1 / 26.0.0.25388281.
- OPNsense Community Edition como firewall principal del laboratorio.
- AOS-CX Switch Simulator 10.18.0001.
- Cisco Packet Tracer 9.0.1 como herramienta auxiliar.
- FortiGate-VM / FortiOS 7.6.7 únicamente como plataforma inicialmente evaluada y antecedente de la decisión de cambio.

## Redes virtuales

| Red | Tipo | Direccionamiento / función |
|---|---|---|
| VMnet1 | Host-only | 192.168.29.0/24. Administración fuera de banda del simulador. |
| VMnet8 | NAT | 172.16.250.0/24. Acceso WAN/NAT del laboratorio. |
| TRUNK-FW-SWCPD | LAN Segment | Transporte del trunk 802.1Q entre OPNsense y SW-CPD. |
| WAN_BACKUP | Bridged | Puente sobre Realtek RTL8188EU Wireless LAN 802.11n USB 2.0; salida WAN de respaldo. |

La red VMnet8 se modificó desde un direccionamiento inicial 192.168.60.0/24 a 172.16.250.0/24 para evitar solapamiento con la VLAN 60 del diseño.

## Máquinas desplegadas

### FW-CPD
- OPNsense Community Edition.
- Adaptador VMware asociado a `em0`: VMnet8, función WAN.
- Adaptador VMware asociado a `em1`: VMnet1, administración temporal del laboratorio.
- Adaptador VMware asociado a `em2`: segmento `TRUNK-FW-SWCPD`, interfaz padre del enlace 802.1Q hacia SW-CPD.
- Recursos iniciales previstos para laboratorio: 2 vCPU, 4 GB RAM y 20 GB de disco, ajustables si las pruebas lo requieren.
- La imagen se obtiene desde la descarga oficial de OPNsense, arquitectura amd64 y tipo DVD/ISO.

### SW-CPD
- AOS-CX Switch Simulator.
- VMware Adapter 1 -> `mgmt`: VMnet1, gestión OOB temporal del simulador.
- VMware Adapter 2 -> `1/1/1`: trunk 802.1Q mediante `TRUNK-FW-SWCPD` hacia OPNsense.
- VMware Adapter 3 -> `1/1/2`: acceso PC-IT / VLAN30.
- VMware Adapter 4 -> `1/1/3`: acceso VLAN80 durante la validación WIFI_CORP.
- La correspondencia se verificó experimentalmente mediante tráfico y tablas MAC; no se deduce del estado visual Up/Down.

### Servicios auxiliares
- SRV-DC01: Windows Server, AD DS y DNS, 192.168.50.10.
- SRV-FS01: Debian/Linux, SMB/Samba, 192.168.50.11.
- Clientes Windows representativos de las VLAN de usuario.

## Antecedente FortiGate-VM

Se desplegó inicialmente FortiGate-VM con FortiOS 7.6.7 y se comprobó conectividad WAN y enlace con el simulador AOS-CX. La licencia de evaluación disponible limitaba la reproducción completa de la matriz de políticas. Se decidió conservar esta experiencia como incidencia y decisión técnica documentada, pero no continuar construyendo sobre una plataforma que obligase a reducir artificialmente las pruebas.

## Criterio de implementación

La configuración se realizará de forma incremental. Primero se validará el enlace troncal y un número reducido de VLAN; posteriormente se incorporará el resto de segmentos, servicios y reglas de OPNsense.

> La interfaz VMnet1 se utiliza para administración del simulador y no representa la VLAN 70 GESTION de la arquitectura municipal.

## Estado de validación

Se ha validado VLAN70 GESTION de extremo a extremo entre SW-CPD (`192.168.70.10`) y OPNsense (`192.168.70.1`). Una captura sobre `em2` confirmó tráfico IEEE 802.1Q con tag 70. Tras incorporar una regla ICMP de validación en la interfaz GESTION, la comunicación respondió correctamente.

VLAN30 PLANTA_2 está validada de extremo a extremo, con `1/1/2` como access y `1/1/1` como trunk. La SVI temporal 192.168.30.2 del switch se retiró y OPNsense 192.168.30.1 queda como gateway. VLAN80 WIFI_CORP también está validada a nivel L2 y DHCP: Kea asignó 192.168.80.50 al cliente de prueba. La antigua VLAN29 temporal fue eliminada y la GUI del switch se administra por `mgmt`/VMnet1.

La explicación detallada del funcionamiento de access/trunk, subinterfaces VLAN, filtrado stateful y metodología de diagnóstico se mantiene en `docs/implementacion/segmentacion-firewall-opnsense.md`.


## Inventario final para P19

La campaña de reproducibilidad confirmó VMware Workstation Pro 26H1, VMnet8 NAT sobre 172.16.250.0/24, WAN_BACKUP en puente sobre el adaptador Wi-Fi físico y el LAN Segment `TRUNK-FW-SWCPD`. En FW-CPD se verificó la correspondencia em0/VMnet8, em1/VMnet1 auxiliar, em2/trunk y em3/WAN_BACKUP. Las VLAN 10-100 y sus gateways .1/24 se contrastaron directamente en OPNsense. Las configuraciones AOS-CX se guardaron mediante las opciones de persistencia disponibles en la interfaz de administración. No existen capturas finales que documenten la ejecución de `write memory` ni la comparación de `startup-config`. El backup completo de OPNsense se conserva fuera de Git cuando contiene secretos; el repositorio solo debe recibir versiones saneadas.
