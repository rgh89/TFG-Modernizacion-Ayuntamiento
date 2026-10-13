# 13. Anexos

Los anexos reúnen el material necesario para respaldar la memoria sin sobrecargar el cuerpo principal. La selección definitiva de figuras se controla mediante `MATRIZ-MAESTRA-MAQUETACION-EVIDENCIAS.md`.

## Anexo A. Evidencias de la campaña experimental

La campaña se organiza con la misma nomenclatura P01-P19 utilizada durante la ejecución:

- A.1 — P01 Topología e inventario.
- A.2 — P02 Segmentación VLAN.
- A.3 — P03 Trunk OPNsense–SW-CPD.
- A.4 — P04 Trunks de planta.
- A.5 — P05 Gestión VLAN70.
- A.6 — P06 DHCP WiFi.
- A.7 — P07 AD/DNS.
- A.8 — P08 Integración Debian–AD.
- A.9 — P09 Samba autorizado.
- A.10 — P10 Samba denegado.
- A.11 — P11 Administración autorizada.
- A.12 — P12 Default-deny.
- A.13 — P13 Impresión segmentada.
- A.14 — P14 WiFi pública.
- A.15 — P15 WiFi corporativa.
- A.16 — P16 DMZ y publicación HTTPS.
- A.17 — P17 WireGuard.
- A.18 — P18 Failover/failback (RQ4/H4).
- A.19 — P19 Persistencia y reproducibilidad.

Las capturas incluidas serán una selección de las evidencias disponibles. El repositorio conservará el conjunto completo. No se duplicarán imágenes equivalentes únicamente para aumentar el volumen documental.

## Anexo B. Configuraciones técnicas relevantes

Incluirá únicamente fragmentos necesarios para comprender o reproducir el escenario:

- interfaces y VLAN de OPNsense;
- aliases y reglas representativas;
- NAT relevante;
- gateways y grupo WAN_FAILOVER;
- configuración WireGuard saneada;
- VLAN, puertos access/trunk y gestión AOS-CX;
- configuración relevante de Samba/Winbind, CUPS y Apache.

No se incluirán contraseñas, claves privadas, secretos ni exports completos sin sanear.

## Anexo C. Matrices e inventarios

- matriz completa de comunicaciones;
- tabla de VLAN, subredes, gateways y función;
- inventario de equipos y servicios;
- correspondencia RQ/H ↔ P01-P19 ↔ evidencias;
- tabla consolidada de resultados cuando su extensión desaconseje mantenerla íntegra en el cuerpo.

## Anexo D. Reproducibilidad del laboratorio

Recogerá la información necesaria para reconstruir el escenario:

- inventario de máquinas virtuales;
- relación VM → vNIC → VMnet/LAN Segment → interfaz/puerto → VLAN/red → IP → función;
- versiones principales;
- orden de construcción;
- persistencia de configuraciones;
- referencia a la guía de reproducción del laboratorio.

## Criterio de figuras y tablas

Las figuras y tablas se numerarán automáticamente durante la maquetación final. Las evidencias del anexo podrán utilizar numeración específica por anexo si la plantilla académica lo permite. El documento final deberá generar índice general, índice de figuras, índice de tablas y relación de anexos.

Las referencias desde el cuerpo deberán ser cruzadas y explícitas, por ejemplo: «véase Anexo A.17», evitando referencias ambiguas como «véase la captura siguiente».

## Repositorio como material complementario

GitHub conserva trazabilidad adicional: resultados estructurados, configuraciones, incidencias y evidencias que no resulte útil insertar en la memoria. La memoria y los anexos no pretenden reproducir cada archivo del repositorio, sino seleccionar el material necesario para sostener las afirmaciones académicas del trabajo.
