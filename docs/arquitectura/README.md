# Arquitectura

Esta carpeta contiene la documentación del diseño de red propuesto para el entorno municipal.

## Documentos

- `arquitectura-inicial.md`: escenario de partida, infraestructura existente y alcance de la modernización.
- `arquitectura-propuesta.md`: visión consolidada de la solución.
- `segmentacion-vlan.md`: definición y finalidad de las nueve VLAN.
- `direccionamiento-ip.md`: subredes, gateways, direcciones fijas y DHCP.
- `matriz-comunicaciones.md`: comunicaciones permitidas y bloqueadas y referencia para las políticas del FortiGate.
- `topologia-fisica.md`: distribución de switches, AP, puertos y enlaces troncales.

La solución se limita a una única sede. El firewall centraliza el routing inter-VLAN y el control de comunicaciones. Los servicios corporativos preexistentes se reproducen únicamente con el nivel necesario para validar la nueva arquitectura.
