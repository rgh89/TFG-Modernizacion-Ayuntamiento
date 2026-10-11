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


## Estado de ejecución a 2026-10-11

P01-P15 se encuentran cerradas con resultado PASS. P16-P19 permanecen pendientes.

P14 validó PC-WIFI-PUBLICO en `192.168.90.50/24`, con gateway y DNS `192.168.90.1`. Tras corregir la precedencia de la regla DNS documentada en INC-10, el cliente resolvió `google.com` mediante OPNsense, estableció HTTPS a Internet y navegó correctamente. Se verificó además el aislamiento: DC01 `192.168.50.10:53`, FS01 `192.168.50.11:445`, SW-CPD `192.168.70.10:443` y WEB01 `192.168.100.10:443` resultaron inaccesibles; el intento HTTPS a WEB01 desde navegador terminó en timeout.

Para P07-P13 se consolidaron los siguientes criterios:
- P07 usa DNS/SRV, puertos funcionales de AD y localización del DC; ICMP no es requisito.
- P08 exige integración real de SRV-FS01 con AD, no solo conectividad.
- P09/P10 separan acceso de red SMB de autorización del recurso.
- P11/P12 comparan origen administrativo autorizado frente a origen no autorizado; PC-IT y PC-Urbanismo comparten VLAN30, por lo que la diferencia observada no depende únicamente de la VLAN.
- P13 valida el servicio de impresión de extremo a extremo: PC-IT (VLAN30) → IPP/TCP 631 → PRN-01 (VLAN60) → CUPS/CUPS-PDF. La cola `PDF` procesó un trabajo de `informatica.TFG` y generó el PDF correspondiente. TCP/9100 no se usa porque PRN-01 no tiene servicio escuchando en ese puerto.

P15 validó WIFI_CORP desde `192.168.80.50/24`: resolución corporativa mediante DC01 y externa mediante OPNsense, SMB a FS01, IPP/CUPS a PRN-01, acceso HTTPS a WEB01/DMZ e Internet; el acceso a gestión SW-CPD:443 quedó bloqueado. El acceso web a CUPS confirmó funcionalmente el servicio de impresión. La solicitud de credenciales Samba desde un cliente no unido al dominio no se considera evidencia de autenticación completada; la autorización Samba permanece demostrada por P09/P10.

Los resultados observados y las referencias de evidencia se mantienen en `docs/pruebas/resultados.csv` y `docs/evidencias/registro-evidencias.md`.
