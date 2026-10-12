# Instalación de máquinas virtuales

Este directorio documenta de forma reproducible el despliegue de las máquinas virtuales utilizadas en el laboratorio.

El objetivo no es crear tutoriales extensos, sino registrar para cada VM:
- función dentro de la arquitectura;
- sistema operativo y versión;
- recursos asignados;
- adaptadores/redes VMware;
- parámetros relevantes de instalación;
- configuración de red final;
- software o roles necesarios;
- comprobaciones básicas;
- incidencias relevantes.

## Máquinas previstas

| VM | Función | Documento |
|---|---|---|
| FW-CPD | Firewall OPNsense | `fw-cpd-opnsense.md` |
| SW-CPD | Switching AOS-CX | Pendiente |
| SW-PBJ | Switching AOS-CX | Pendiente |
| SW-P1 | Switching AOS-CX | Pendiente |
| SW-P2 | Switching AOS-CX | Pendiente |
| SRV-DC01 | AD DS + DNS | Pendiente |
| SRV-FS01 | SMB/Samba | Pendiente |
| PC-PB-01 | Cliente VLAN10 | Pendiente |
| PC-P1-01 | Cliente VLAN20 | Pendiente |
| PC-IT-01 | Cliente/administración VLAN30 | Pendiente |
| PC-POL-01 | Cliente VLAN40 | Pendiente |

Las capturas se obtendrán principalmente cuando la configuración esté estabilizada. Durante el montaje se prioriza completar y validar el laboratorio.
