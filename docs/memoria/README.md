# Material de trabajo y trazabilidad de la memoria del TFG

> **Área de trabajo — TFG Tipo B: Investigación aplicada.** Los archivos Markdown conservan el desarrollo modular y la trazabilidad histórica de la investigación. La memoria Word/PDF entregable se revisa por separado: **no hay sincronización automática** entre estas versiones.

## Criterio de trabajo

- El trabajo se redacta y evalúa como **investigación aplicada**, no como una simple descripción de infraestructura.
- El laboratorio municipal constituye el entorno experimental sobre el que se contrastan las preguntas de investigación y las hipótesis.
- GitHub actúa como borrador vivo, repositorio técnico y soporte de reproducibilidad.
- La documentación técnica detallada permanece en `docs/implementacion`, `docs/arquitectura` y el resto de carpetas técnicas.
- P01-P19 constituye la batería experimental principal y ya está cerrada.
- Cada conclusión debe poder trazarse hasta una pregunta/hipótesis, una prueba y una evidencia. RQ4/H4 incorpora formalmente la disponibilidad de la conectividad exterior mediante Multi-WAN, contrastada por P18.
- Las referencias, figuras y tablas se adaptarán al formato exigido por la plantilla definitiva.

## Estructura modular histórica del repositorio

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

## Estado documental — 03/11/2026

La campaña experimental está cerrada: **P01-P15 PASS, P16 PARCIAL y P17-P19 PASS**. P16 permanece como resultado parcial documentado por limitación del entorno experimental; no se fuerza su conversión a PASS.

El PDF revisado de 121 páginas contiene 9 capítulos principales y cuatro anexos (A–D), además de los índices de ilustraciones y tablas. Su estructura **no coincide uno a uno** con los nombres numerados de este directorio, que incluyen borradores históricos. No deben utilizarse los Markdown como copia automática del PDF definitivo.

Las 19 pruebas están cerradas: 18 PASS y P16 PARCIAL. El CSV identifica P01 y P19 como apoyo experimental. La [matriz de maquetación y evidencias](MATRIZ-MAESTRA-MAQUETACION-EVIDENCIAS.md) usa ahora la numeración real de ilustraciones del cuerpo del PDF y no presupone que las imágenes originales estén publicadas en Git.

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

`MATRIZ-MAESTRA-MAQUETACION-EVIDENCIAS.md` documenta la correspondencia entre P01–P19 y las ilustraciones seleccionadas del PDF, además de las evidencias que permanecen bajo custodia privada.

La numeración y el índice del PDF deben contrastarse con los pies reales de sus 61 ilustraciones y 21 tablas. Los cambios en este repositorio **no corrigen automáticamente** los índices, las referencias cruzadas ni la paginación del Word/PDF.

## Pendientes del documento entregable y del repositorio

1. En el **Word/PDF**, actualizar el índice de ilustraciones y sus referencias internas, reparar las separaciones de títulos/tablas y revisar la Tabla 19 de trazabilidad. No modificar el pie original de ninguna ilustración o tabla salvo decisión expresa del autor.
2. Verificar las referencias de evidencias con el conjunto original custodiado: una etiqueta en Markdown no demuestra que exista una imagen con ese nombre en Git.
3. Corregir los metadatos del autor del PDF y reexportar desde la versión Word actual.
4. En Git, la clasificación de P01, las aclaraciones de P12/P15 y la documentación de pruebas se han ajustado. **La licencia y el acceso al tribunal quedan pendientes de decisión/gestión.**

No publicar XML completo de OPNsense, capturas con hashes de credenciales, claves WireGuard, PSK ni máquinas virtuales.
