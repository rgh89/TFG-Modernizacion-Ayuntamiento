# Campaña experimental P01–P19

La campaña del laboratorio está **finalizada**: **18 pruebas PASS y P16 PARCIAL**. Se conserva el resultado observado, incluso cuando no se alcanza la validación completa.

## Archivos

- [`plan-pruebas.md`](plan-pruebas.md): plan y procedimientos definidos para la campaña.
- [`resultados.csv`](resultados.csv): resultados estructurados P01–P19; P01 y P19 son de apoyo metodológico y no se usan para contrastar una hipótesis independiente.
- [Registro maestro de evidencias](../evidencias/registro-evidencias.md): correspondencia entre pruebas, resultados y evidencias.
- [Cierre y custodia de evidencias](../evidencias/CIERRE-EVIDENCIAS-2026-10-19.md): alcance probado, material privado y exclusiones de seguridad.
- [Guía de reproducción del laboratorio](../implementacion/GUIA-REPRODUCCION-LABORATORIO.md): plataforma, redes y orden de despliegue.

## Límites de interpretación

- **P12 (PASS):** las capturas finales muestran conexiones TCP no establecidas desde PC-Urbanismo hacia dos destinos administrativos y acceso SMB permitido hacia FS01. Sin un registro de firewall correlacionado, una conexión fallida **no identifica por sí sola** la regla que produjo el resultado. Otras comprobaciones SSH registradas en CSV no deben presentarse como capturas finales si no están disponibles.
- **P15 (PASS):** el acceso desde WIFI_CORP a WEB01 en el puerto 443 acredita **conectividad TCP/443**, no por sí solo una negociación TLS o transacción HTTPS completa.
- **P16 (PARCIAL):** se comprobaron servicios HTTP/HTTPS locales en WEB01 y aislamiento de DMZ, pero no se demostró la publicación HTTPS de extremo a extremo desde la WAN simulada, ni el procesamiento efectivo del DNAT.
- **P18 (PASS):** failover/failback funcional; no se midieron tiempos de recuperación ni pérdida de paquetes.
- **P19 (PASS):** inventario, configuraciones persistentes y copia de OPNsense; no se ejecutó una restauración completa desde cero.

Los archivos originales sensibles y copias de configuración completas se custodian **fuera de Git**. No deducir que un nombre de evidencia descrito aquí implica la presencia física de esa captura en GitHub.
