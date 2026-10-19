# Evidencias del laboratorio

Este directorio documenta las evidencias técnicas de implementación y de la campaña experimental. El objetivo es conservar pruebas que acrediten afirmaciones concretas, no capturas decorativas.

## Documentos canónicos

- `registro-evidencias.md`: índice maestro y estado final de las evidencias.
- `plan-demostraciones-P01-P19.md`: procedimiento y criterios utilizados durante la campaña.
- `CIERRE-EVIDENCIAS-2026-10-19.md`: auditoría del ZIP, límites de P16/P19 y custodia segura de capturas/configuraciones.

Los subdirectorios históricos `01_entorno`, `02_switching`, `03_fortigate`, `04_servidores` y `05_pruebas` proceden de la fase inicial. En particular, `03_fortigate` se conserva solo como antecedente porque FortiGate-VM fue sustituido por OPNsense para la implementación principal.

## Conservación final

La campaña P01-P19 está cerrada. La memoria y el Anexo A incorporan una selección de las evidencias necesarias para justificar los resultados. El conjunto original de capturas puede conservarse fuera de Git como archivo de respaldo; GitHub no necesita contener todas las imágenes si la trazabilidad queda documentada.

Las máquinas virtuales se conservan externamente y no se versionan en Git por tamaño, licencias y posible presencia de información sensible. Git debe contener principalmente documentación, resultados estructurados y, cuando proceda, configuraciones saneadas.

## Criterios

- Cada evidencia debe probar una afirmación concreta.
- No repetir capturas equivalentes si una selección menor acredita el mismo resultado.
- No incluir contraseñas, claves privadas, PSK, licencias, ISO, OVA, VMDK ni exports completos con secretos.
- Mantener la nomenclatura original de los ficheros cuando ya está referenciada desde la memoria.
- P16 permanece PARCIAL: se verificaron el servicio web local y el aislamiento de la DMZ, pero no se demostró de extremo a extremo la publicación HTTPS desde el escenario WAN simulado.
- P18 acredita failover y failback de la conectividad exterior, sin métricas reproducibles de tiempo de conmutación o pérdida de paquetes.

## Estado

Implementación, campaña experimental y cierre P19 finalizados: **P01-P15 PASS, P16 PARCIAL y P17-P19 PASS**.
