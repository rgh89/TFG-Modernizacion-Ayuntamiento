# Borrador vivo de la memoria del TFG

> **Área de trabajo temporal — TFG Tipo B: Investigación aplicada.** Estos documentos sirven para redactar y revisar progresivamente los apartados de la memoria antes de trasladarlos al documento académico definitivo.

## Criterio de trabajo

- El trabajo se redactará y evaluará como **investigación aplicada**, no como un TFG Tipo A de desarrollo técnico.
- El laboratorio municipal constituye el entorno experimental sobre el que se contrastan las preguntas de investigación y las hipótesis.
- GitHub actúa como borrador vivo, repositorio técnico y soporte de reproducibilidad.
- La documentación técnica detallada permanece en `docs/implementacion`, `docs/arquitectura` y el resto de carpetas técnicas.
- Los resultados se completarán únicamente con pruebas realmente ejecutadas.
- P01-P19 constituye la batería experimental principal y ha generado el conjunto estructurado de resultados.
- Cada conclusión deberá poder trazarse hasta una pregunta/hipótesis, una prueba y una evidencia.
- Las referencias bibliográficas y figuras se adaptarán al formato exigido por la plantilla definitiva.

## Estructura de trabajo

1. Introducción y motivación.
2. Estado del arte / marco tecnológico.
3. Preguntas de investigación, hipótesis y objetivos.
4. Metodología de investigación.
5. Diseño del escenario y de la solución experimental.
6. Implementación del laboratorio.
7. Experimentos y resultados.
8. Discusión.
9. Reproducibilidad.
10. Conclusiones y líneas futuras.
11. Referencias.
12. Declaración de uso de IA.
13. Anexos.

## Flujo

```text
Problema y preguntas de investigación
              ↓
Diseño del experimento
              ↓
Laboratorio real
              ↓
P01-P19 + evidencias + dataset de resultados
              ↓
Análisis por RQ/H
              ↓
Discusión y conclusiones
              ↓
Memoria Word definitiva
```

La finalidad es mantener alineados el trabajo técnico y la metodología de investigación exigida para la tipología B, evitando convertir la memoria en una simple descripción de infraestructura.


## Estado de revisión — 08/10/2026

La estructura canónica de la memoria es la numerada 00-13 descrita en este README. Existen archivos históricos con numeración duplicada (`02-preguntas-investigacion-hipotesis.md`, `03-metodologia.md`, `05-discusion.md`, `07-conclusiones-trabajo-futuro.md`, `08-referencias.md` y `09-declaracion-ia.md`) que deben considerarse borradores anteriores y no capítulos canónicos.

### Estado por capítulo

- 00 Resumen/Abstract: base válida; completar al final con resultados reales.
- 01 Introducción: base sólida y alineada con investigación aplicada.
- 02 Estado del arte: pendiente de desarrollo bibliográfico; es el mayor vacío actual.
- 03 RQ/H/objetivos: estructura válida; campaña P01-P19 ya disponible para cerrar trazabilidad.
- 04 Metodología: suficientemente desarrollada para iniciar la campaña experimental.
- 05 Diseño: actualizado con VLAN100 DMZ, WireGuard y doble WAN.
- 06 Implementación: actualizado al estado funcional final del laboratorio.
- 07 Experimentos/resultados: campaña P01-P19 consolidada; revisar únicamente coherencia editorial y trazabilidad.
- 08 Discusión: P01-P19 ya disponible; pendiente consolidar la discusión final.
- 09 Reproducibilidad: base válida; completar dataset/artefactos finales.
- 10 Conclusiones: no cerrar antes del contraste de H1-H3.
- 11 Referencias: pendiente de poblar en paralelo al desarrollo del estado del arte.
- 12 Declaración IA: revisar contra la normativa/plantilla final de Mundae antes de entrega.
- 13 Anexos: completar con matriz, plan P01-P19, configuraciones y evidencias finales.

### Prioridades

1. Consolidar discusión, conclusiones, anexos y referencias a partir de P01-P19 ya ejecutada.
2. Desarrollar capítulo 2 con bibliografía realmente consultada.
3. Poblar referencias conforme se redacta el marco tecnológico.
4. Completar capítulo 7 prueba a prueba.
5. Redactar discusión y conclusiones solo cuando exista evidencia suficiente.
