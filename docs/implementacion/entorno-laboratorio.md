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
| TFG-TRUNK | LAN Segment | Transporte del trunk 802.1Q entre OPNsense y SW-CPD. |

La red VMnet8 se modificó desde un direccionamiento inicial 192.168.60.0/24 a 172.16.250.0/24 para evitar solapamiento con la VLAN 60 del diseño.

## Máquinas desplegadas

### FW-CPD
- OPNsense Community Edition.
- Adaptador 1: VMnet8, función WAN.
- Adaptador 2: segmento `TFG-TRUNK`, enlace LAN/trunk hacia SW-CPD.
- Recursos iniciales previstos para laboratorio: 2 vCPU, 4 GB RAM y 20 GB de disco, ajustables si las pruebas lo requieren.
- La imagen se obtiene desde la descarga oficial de OPNsense, arquitectura amd64 y tipo DVD/ISO.

### SW-CPD
- AOS-CX Switch Simulator.
- Adaptador de gestión: VMnet1.
- Adaptador de datos: `TFG-TRUNK`.

### Servicios auxiliares
- SRV-DC01: Windows Server, AD DS y DNS, 192.168.50.10.
- SRV-FS01: Debian/Linux, SMB/Samba, 192.168.50.11.
- Clientes Windows representativos de las VLAN de usuario.

## Antecedente FortiGate-VM

Se desplegó inicialmente FortiGate-VM con FortiOS 7.6.7 y se comprobó conectividad WAN y enlace con el simulador AOS-CX. La licencia de evaluación disponible limitaba la reproducción completa de la matriz de políticas. Se decidió conservar esta experiencia como incidencia y decisión técnica documentada, pero no continuar construyendo sobre una plataforma que obligase a reducir artificialmente las pruebas.

## Criterio de implementación

La configuración se realizará de forma incremental. Primero se validará el enlace troncal y un número reducido de VLAN; posteriormente se incorporará el resto de segmentos, servicios y reglas de OPNsense.

> La interfaz VMnet1 se utiliza para administración del simulador y no representa la VLAN 70 GESTION de la arquitectura municipal.
