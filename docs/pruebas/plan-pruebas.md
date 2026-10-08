# Plan de pruebas P01-P19

La definición canónica de la campaña experimental se mantiene en:

- `docs/evidencias/plan-demostraciones-P01-P19.md`
- `docs/evidencias/registro-evidencias.md`
- `docs/pruebas/resultados.csv`

La versión inicial de este archivo contenía una numeración P01-P19 anterior a la estabilización del laboratorio. Para evitar dos significados distintos para un mismo identificador, queda sustituida por la batería final.

## Batería final

| ID | Demostración |
|---|---|
| P01 | Topología e inventario lógico |
| P02 | Existencia y segmentación de VLAN |
| P03 | Trunk OPNsense ↔ SW-CPD |
| P04 | Trunks SW-CPD ↔ switches de planta |
| P05 | Gestión mediante VLAN70 |
| P06 | DHCP WIFI_CORP y WIFI_PUBLICA |
| P07 | Active Directory y DNS |
| P08 | Integración de Debian con Active Directory |
| P09 | Samba: acceso autorizado |
| P10 | Samba: denegación/permisos |
| P11 | Administración autorizada de servidores |
| P12 | Default-deny inter-VLAN |
| P13 | Impresión segmentada |
| P14 | WIFI_PUBLICA aislada |
| P15 | WIFI_CORP y servicios autorizados |
| P16 | DMZ: HTTP/HTTPS y aislamiento |
| P17 | WireGuard y mínimo privilegio |
| P18 | Failover/failback WAN |
| P19 | Persistencia y reproducibilidad |

Cada ejecución debe registrar RQ/H relacionada, condiciones, origen, destino, procedimiento, resultado esperado, resultado observado, cumplimiento y evidencia.
