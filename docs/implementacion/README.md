# Implementación del laboratorio

Esta sección documenta el despliegue real y ya estabilizado del laboratorio utilizado para implementar y validar la arquitectura propuesta.

## Estado

**Implementación funcional cerrada a 08/10/2026.** La campaña formal P01-P19 está cerrada: P01-P15 PASS, P16 PARCIAL y P17-P19 PASS. La fase pendiente es documental y académica; no se amplía el laboratorio salvo que aparezca una incoherencia demostrada.

## Contenido

- `entorno-laboratorio.md`: VMware, redes virtuales y plataforma.
- `despliegue-switching.md` y `despliegue-switches-planta.md`: AOS-CX, VLAN y trunks.
- `despliegue-opnsense.md`: firewall principal.
- `despliegue-fortigate.md`: antecedente histórico descartado como plataforma final.
- `segmentacion-firewall-opnsense.md`: desarrollo técnico y diagnóstico.
- `servidores.md` y `maquinas-virtuales/`: servicios auxiliares.
- `clientes.md`: clientes representativos.
- `incidencias.md`: problemas relevantes, diagnóstico y resolución.
- `GUIA-REPRODUCCION-LABORATORIO.md`: reconstrucción del escenario final y criterios de reproducibilidad.

La configuración final incluye VLAN10-100, AD/DNS, Samba, impresión representativa, WIFI_CORP/WIFI_PUBLICA, DMZ, HTTP/HTTPS, WireGuard y doble WAN con failover/failback.
