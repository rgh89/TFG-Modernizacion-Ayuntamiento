# Defensa del TFG — Tipología B

Material de preparación de la defensa del trabajo **Modernización tecnológica de un Ayuntamiento** (Ingeniería Informática, Mundae).

## Requisitos oficiales consultados

- Exposición oral: **15 minutos**.
- Preguntas del tribunal: **5 minutos**.
- Presentación: **máximo recomendado de 10 diapositivas** y uso de la **plantilla oficial de Mundae**.
- Defensa online. Conviene disponer de acceso al repositorio por si el tribunal solicita revisar pruebas, y facilitar el acceso al tribunal con la antelación exigida por la normativa.
- La demo en vivo se recomienda especialmente para tipologías A y C; no se presupone obligatoria en la modalidad B.

Estos tiempos y criterios proceden de la normativa y guía oficiales del TFG facilitadas para la revisión. El calendario concreto de la convocatoria 2026/2027 se confirmará con Javier/Coordinación.

## Estructura de una presentación de 10 diapositivas

| Nº | Tema | Tiempo orientativo |
|---:|---|---:|
| 1 | Título y contribución | 0:45 |
| 2 | Problema y alcance representativo | 1:25 |
| 3 | RQ1–RQ4 e H1–H4 | 1:15 |
| 4 | Metodología y baseline de comportamiento esperado | 1:30 |
| 5 | Arquitectura: OPNsense, Aruba, VLAN, WireGuard, DMZ, WAN | 2:00 |
| 6 | Pruebas de segmentación P02–P05 | 1:20 |
| 7 | Flujos autorizados y restringidos, Wi-Fi y VPN | 1:40 |
| 8 | P16 PARCIAL: publicación exterior no demostrada | 1:20 |
| 9 | Resultados, P18 failover/failback y P19 | 1:30 |
| 10 | Conclusiones, limitaciones y trabajo futuro | 1:45 |

La suma es orientativa, aproximadamente 14–15 minutos. Ajustar el ensayo a 14–14:40 para conservar margen.

## Evidencias del PDF útiles para responder preguntas

- **p. 33:** topología implementada (Ilustración 2).
- **p. 68:** VLAN en SW-CPD (P02; Ilustración 6).
- **pp. 82–83:** intentos TCP no establecidos desde PC-Urbanismo y SMB autorizado (P12; Ilustraciones 25–26).
- **p. 91:** conectividad **TCP/443** de WIFI_CORP a WEB01 (P15; Ilustración 38).
- **pp. 92–94:** P16; funcionamiento local WEB01 y aislamiento, sin validación completa de publicación desde WAN.
- **pp. 98–101:** P18; conmutación al enlace WAN de respaldo y retorno al principal.
- **pp. 102 y 116–120:** P19 y reproducibilidad documental.

Las referencias anteriores corresponden a la copia PDF revisada de 121 páginas. Si se modifica su paginación, habrá que revisarlas.

## Respuestas que conviene ensayar

1. **¿Qué aporta como investigación aplicada?** Formular requisitos, hipótesis y criterios antes del experimento, implementar y contrastar una arquitectura, incluyendo desviaciones.
2. **¿Qué significa el baseline?** Comportamiento esperado definido previamente; no una red municipal real medida.
3. **¿Por qué P16 PARCIAL?** El servicio local y el aislamiento se verificaron, pero no la publicación HTTPS externa ni el procesamiento efectivo del DNAT; causa no determinada.
4. **¿P12 identifica la regla que bloqueó?** No; las capturas muestran fallos TCP, sin identificar por sí solas el mecanismo causante.
5. **¿P15 demuestra HTTPS?** Demuestra TCP/443 hacia WEB01; no una negociación TLS completa.
6. **¿Qué se validó de Wi-Fi?** Separación lógica y políticas, no cobertura ni radiofrecuencia.
7. **¿P18 demuestra alta disponibilidad?** No; demuestra failover/failback funcional de dos WAN, sin métricas de tiempos y con otros puntos únicos de fallo.
8. **¿P19 acredita una restauración completa?** No; acredita documentación y preservación de configuraciones.
9. **¿Por qué PC-IT en VLAN30?** Acceso inter-VLAN autorizado a gestión VLAN70; limitación L2 que sería preferible resolver con una VLAN TI propia.
10. **¿Cumple ENS?** No se acredita la adecuación; harían falta análisis formal de riesgos, controles adicionales y evaluación normativa.
11. **¿Por qué no todas las capturas están en Git?** Custodia privada de evidencias y artefactos sensibles; el tribunal debe poder acceder a las evidencias citadas mediante un medio seguro.
12. **¿Cómo se utilizó IA?** Apoyo técnico/documental y revisión, con ejecución y validación del laboratorio por el autor.

## Material y seguridad

La presentación PowerPoint editable y el guion de ensayo se prepararon **como archivos de entrega separados del repositorio**; no se han cargado binarios aquí. El GitHub es la fuente de documentación, resultados y trazabilidad. No subir XML de OPNsense sin saneado, hashes de administración, claves WireGuard, PSK ni máquinas virtuales.

## Pendientes administrativos

- Recibir o descargar la **plantilla oficial PowerPoint de Mundae** y trasladar las 10 diapositivas a ese diseño.
- Confirmar la fecha y condiciones de la convocatoria 2026/2027 con Javier/Coordinación.
- Conceder acceso al tribunal al repositorio privado con la antelación exigida.
- Elegir de forma expresa una licencia reconocida para los materiales propios; no se ha añadido un archivo LICENSE automáticamente porque modifica sus condiciones de reutilización.

