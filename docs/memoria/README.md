# Borrador vivo de la memoria del TFG

> **Área de trabajo — TFG Tipo B: Investigación aplicada.** Estos documentos sirven para consolidar la memoria académica definitiva a partir del laboratorio y de la campaña P01-P19 ya finalizados.

## Criterio de trabajo

- El trabajo se redacta y evalúa como **investigación aplicada**, no como una simple descripción de infraestructura.
- El laboratorio municipal constituye el entorno experimental sobre el que se contrastan las preguntas de investigación y las hipótesis.
- GitHub actúa como borrador vivo, repositorio técnico y soporte de reproducibilidad.
- La documentación técnica detallada permanece en `docs/implementacion`, `docs/arquitectura` y el resto de carpetas técnicas.
- P01-P19 constituye la batería experimental principal y ya está cerrada.
- Cada conclusión debe poder trazarse hasta una pregunta/hipótesis, una prueba y una evidencia. RQ4/H4 incorpora formalmente la disponibilidad de la conectividad exterior mediante Multi-WAN, contrastada por P18.
- Las referencias, figuras y tablas se adaptarán al formato exigido por la plantilla definitiva.

## Estructura canónica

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

## Estado de consolidación — 12/10/2026

La campaña experimental está cerrada: **P01-P15 PASS, P16 PARCIAL y P17-P19 PASS**. P16 permanece como resultado parcial documentado por limitación del entorno experimental; no se fuerza su conversión a PASS.

### Estado por capítulo

- **00 Resumen/Abstract:** base existente; revisar al final cuando el texto definitivo esté estabilizado.
- **01 Introducción:** base válida; revisión editorial final pendiente.
- **02 Estado del arte:** principal vacío de contenido; requiere desarrollo y bibliografía realmente consultada.
- **03 RQ/H/objetivos:** capítulo canónico `03-preguntas-hipotesis-objetivos.md`, actualizado a RQ1-RQ4/H1-H4.
- **04 Metodología:** capítulo canónico `04-metodologia.md`.
- **05 Diseño:** base desarrollada y alineada con la arquitectura final.
- **06 Implementación:** base desarrollada; requiere revisión editorial y selección de figuras.
- **07 Experimentos/resultados:** P01-P19 consolidados; requiere maquetación y referencias cruzadas.
- **08 Discusión:** consolidada a partir de los resultados finales, incluida RQ4/H4; pendiente contraste bibliográfico tras cerrar capítulo 2.
- **09 Reproducibilidad:** base desarrollada; revisar coherencia con P19 y anexos.
- **10 Conclusiones:** primera versión final redactada a partir de P01-P19; revisar después del estado del arte/discusión bibliográfica.
- **11 Referencias:** pendiente de poblar con fuentes realmente consultadas.
- **12 Declaración IA:** pendiente de adaptar exactamente a la plantilla/normativa de Mundae.
- **13 Anexos:** estructura A-D definida; selección de evidencias controlada por la matriz maestra de maquetación.

## Archivos históricos no canónicos

Se conservan por trazabilidad, pero **no deben incorporarse directamente al documento final**:

- `02-preguntas-investigacion-hipotesis.md`
- `03-metodologia.md`
- `05-discusion.md`
- `07-conclusiones-trabajo-futuro.md`
- `08-referencias.md`
- `09-declaracion-ia.md`
- `borrador-memoria.md`

Su contenido útil se integra, cuando procede, en los capítulos canónicos. No se eliminan a ciegas para conservar el historial del trabajo.

## Maquetación y evidencias

`MATRIZ-MAESTRA-MAQUETACION-EVIDENCIAS.md` define qué evidencias son candidatas para el cuerpo, cuáles se trasladan al Anexo A y cuáles pueden permanecer únicamente como material complementario en Git.

La numeración de figuras y tablas no se fijará manualmente en Markdown. Se generará en el documento final mediante captions y referencias cruzadas para permitir índice general, índice de figuras, índice de tablas y relación de anexos.

## Prioridades actuales

1. Desarrollar el estado del arte con bibliografía académica/oficial verificable.
2. Consolidar referencias y citas.
3. Revisar discusión frente al marco tecnológico.
4. Revisar implementación y reproducibilidad para eliminar texto provisional.
5. Seleccionar físicamente las evidencias/figuras del cuerpo y anexos.
6. Revisar Resumen/Abstract al final.
7. Trasladar la estructura consolidada a la plantilla Word definitiva.
