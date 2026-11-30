# Comprobaciones reproducibles (Python estándar)

Se facilitan dos scripts sin dependencias externas:

1. `python scripts/validar_campana.py` verifica la integridad documental de [resultados.csv](../docs/pruebas/resultados.csv): P01–P19, 18 PASS, P16 PARCIAL, P01/P19 como soporte y los límites de P15/P16.
2. `python scripts/inventariar_zip_evidencias.py /ruta/Informe.zip --salida inventario.csv` calcula tamaño y SHA-256 de los ficheros del ZIP **custodiado privadamente**. No extrae su contenido ni lo publica.

Los scripts validan estructura, nombres y hashes, **no sustituyen la revisión de capturas, configuraciones o resultados en el laboratorio**. El inventario original del ZIP no equivale a una autorización para distribuir su contenido.

Documentación de referencia: [guía de reproducción](../docs/implementacion/GUIA-REPRODUCCION-LABORATORIO.md), [plan de pruebas](../docs/pruebas/plan-pruebas.md), [manifiesto de evidencias](../docs/evidencias/MANIFIESTO-ORIGEN-2026.md).
