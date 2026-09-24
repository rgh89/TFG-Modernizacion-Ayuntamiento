# Entorno de laboratorio

## Plataforma

El laboratorio se ejecuta sobre VMware Workstation Pro en un equipo anfitrión con Windows 11 Pro y 32 GB de memoria RAM.

Herramientas principales:
- VMware Workstation Pro 26H1 / 26.0.0.25388281.
- FortiGate-VM con FortiOS 7.6.7.
- AOS-CX Switch Simulator 10.18.0001.
- Cisco Packet Tracer 9.0.1 como herramienta auxiliar.

## Redes virtuales

| Red | Tipo | Direccionamiento / función |
|---|---|---|
| VMnet1 | Host-only | 192.168.29.0/24. Administración fuera de banda del simulador. |
| VMnet8 | NAT | 172.16.250.0/24. Acceso WAN/NAT del laboratorio. |
| TFG-TRUNK | LAN Segment | Transporte del futuro trunk 802.1Q entre FortiGate y SW-CPD. |

La red VMnet8 se modificó desde un direccionamiento inicial 192.168.60.0/24 a 172.16.250.0/24 para evitar solapamiento con la VLAN 60 del diseño.

## Máquinas desplegadas

### FGT-TFG
- FortiGate-VM.
- Adaptador 1: VMnet8, previsto como WAN.
- Adaptador 2: segmento `TFG-TRUNK`, previsto como enlace LAN/trunk.
- Resto de adaptadores: no utilizados inicialmente.

### SW-CPD
- AOS-CX Switch Simulator.
- Adaptador de gestión: VMnet1.
- Adaptador de datos: `TFG-TRUNK`.
- El mapeo exacto entre adaptadores VMware e interfaces AOS-CX se verificará antes de configurar el trunk.

## Criterio de implementación

La configuración se realizará de forma incremental. Primero se validará un enlace troncal y un número reducido de VLAN; posteriormente se incorporará el resto de segmentos, servicios y políticas.

> La interfaz VMnet1 se utiliza para administración del simulador y no representa la VLAN 70 GESTION de la arquitectura municipal.
