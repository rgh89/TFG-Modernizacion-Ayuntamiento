# Configuraciones

Este directorio reúne documentación y configuraciones **sanitizadas y reproducibles** del laboratorio final.

## Estructura

- `opnsense/`: firewall, VLAN, WAN, WireGuard y criterios de exportación segura.
- `aos-cx/`: switching virtual SW-CPD, SW-PBJ, SW-P1 y SW-P2.
- `windows-server/`: SRV-DC01 y clientes Windows representativos.
- `linux/`: SRV-FS01, SRV-WEB01 y PRN-01.

FortiGate no forma parte de la configuración final. Su evaluación inicial se conserva únicamente en la documentación histórica del proyecto y no en `configs/`.

## Criterio de publicación

No se publican contraseñas, claves privadas, tokens, licencias, PSK, hashes sensibles, datos personales, XML completos de OPNsense sin sanear, ISO/OVA ni discos de máquinas virtuales.

Las capturas constituyen evidencia; `configs/` se reserva para información útil para reconstruir el laboratorio sin exponer secretos.
