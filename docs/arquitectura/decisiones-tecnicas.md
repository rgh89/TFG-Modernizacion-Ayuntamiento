# Registro de decisiones técnicas

## Objetivo
Conservar el razonamiento detrás de las decisiones para poder justificarlo en memoria y defensa.

| Decisión | Alternativa | Motivo principal | Estado |
|---|---|---|---|
| OPNsense como firewall del laboratorio | FortiGate-VM | La evaluación de FortiGate limitaba la reproducción de la matriz completa de políticas | Adoptada |
| Mantener FortiGate como antecedente | Ocultar el intento | La incidencia demuestra evaluación y cambio de tecnología con criterio | Adoptada |
| 9 VLAN funcionales | Red plana / menos segmentos | Separar plantas, Policía, servidores, impresoras, gestión y Wi-Fi | Adoptada |
| OPNsense como gateway inter-VLAN | Routing en switches | Centralizar control y evidencia de política | Adoptada |
| VLAN70 para gestión | Gestión desde cualquier VLAN | Limitar superficie administrativa | Adoptada |
| Servidores directos a SW-CPD | Transportar VLAN50 a SW-P2 | Los servidores están en CPD; no existe necesidad de extender VLAN50 | Adoptada |
| Restringir VLAN en trunks | Permitir todas | Reducir transporte innecesario y reflejar diseño de producción | Adoptada |
| DHCP solo Wi-Fi 80/90 | DHCP general | Mantener direccionamiento controlado en infraestructura/servicios y dinamismo en clientes Wi-Fi | Adoptada |
| AD/DNS + Samba | Más servidores/aplicaciones | Representar servicios municipales suficientes sin ampliar artificialmente el alcance | Adoptada |
| PC-IT como estación administrativa | Administración desde cualquier cliente | Aplicar separación de funciones y mínimo privilegio | Adoptada |
| adminit + sudo en Debian | SSH root | Evitar administración remota directa como root | Adoptada |
| NetBox | Hoja de cálculo aislada | Inventario técnico, IPAM y documentación estructurada reutilizable | Planificada |
| Packet Tracer como representación auxiliar | Rehacer laboratorio en GNS3 | El laboratorio funcional ya existe en VMware+AOS-CX+OPNsense; Packet Tracer aporta una vista didáctica con menor duplicación | Planificada |
| GNS3 solo si aporta una prueba nueva | Duplicar todo el entorno | Evitar repetir trabajo sin valor experimental adicional | Reserva |

## Regla para nuevas decisiones

Cada cambio relevante deberá registrar:
1. problema;
2. alternativas;
3. decisión;
4. justificación;
5. consecuencia;
6. evidencia si existe.
