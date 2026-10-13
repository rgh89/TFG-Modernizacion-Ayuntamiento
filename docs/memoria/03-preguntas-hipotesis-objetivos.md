# 3. Preguntas de investigación, hipótesis y objetivos

> Borrador de trabajo orientado a **TFG Tipo B — Investigación aplicada**. Las hipótesis se contrastan únicamente con resultados obtenidos en el laboratorio y con las pruebas P01-P19 ya ejecutadas.

## Pregunta principal

¿En qué medida el rediseño de una red municipal mediante segmentación lógica, control centralizado de comunicaciones y separación de accesos inalámbricos permite mejorar el aislamiento entre servicios y perfiles manteniendo disponibles los servicios autorizados?

## Preguntas de investigación

**RQ1.** ¿Permite una arquitectura basada en VLAN y enlaces troncales separar de forma reproducible los distintos ámbitos funcionales de una red municipal?

**RQ2.** ¿Permite una política de firewall basada en denegación por defecto restringir las comunicaciones entre segmentos a los flujos expresamente autorizados sin impedir el acceso a los servicios necesarios?

**RQ3.** ¿Permite la separación de las redes Wi-Fi corporativa y pública evitar que los usuarios invitados alcancen recursos internos mientras se mantiene el acceso previsto a Internet?

**RQ4.** ¿Permite una arquitectura con doble enlace WAN y conmutación por fallo mantener la conectividad exterior ante la indisponibilidad controlada del enlace principal y recuperar automáticamente el enlace prioritario tras su restablecimiento?

## Hipótesis

**H1.** La implantación de VLAN diferenciadas y trunks 802.1Q permitirá mantener la separación lógica de los segmentos definidos y transportar únicamente las VLAN previstas por cada enlace.

**H2.** Una política de filtrado inter-VLAN con denegación por defecto y excepciones justificadas permitirá que las pruebas de comunicaciones autorizadas resulten satisfactorias y que las comunicaciones no autorizadas sean bloqueadas.

**H3.** La separación del acceso inalámbrico corporativo y público en VLAN independientes permitirá ofrecer conectividad a ambos perfiles sin que la red pública tenga acceso a los recursos internos restringidos.

**H4.** La configuración de dos enlaces WAN en esquema activo/pasivo permitirá mantener la conectividad exterior ante la caída controlada del enlace principal y recuperar automáticamente el uso del enlace prioritario cuando este vuelva a estar disponible.

## Objetivo general

Diseñar, implementar y evaluar experimentalmente una arquitectura de red segmentada para un entorno municipal ficticio, comprobando mediante un laboratorio reproducible si la solución propuesta satisface los requisitos definidos de segmentación, conectividad y control de comunicaciones.

## Objetivos específicos

1. Caracterizar un escenario municipal de partida y definir sus necesidades de conectividad y segmentación.
2. Diseñar una arquitectura basada en VLAN, enlaces troncales y encaminamiento inter-VLAN mediante OPNsense.
3. Implementar en laboratorio los elementos representativos de la solución: conmutación, firewall, servicios corporativos y accesos inalámbricos.
4. Definir una matriz de comunicaciones que distinga explícitamente los flujos permitidos y bloqueados.
5. Ejecutar un plan de pruebas P01-P19 con condiciones, procedimiento, resultado esperado, resultado observado y evidencia.
6. Analizar los resultados por pregunta de investigación e hipótesis, incluida la disponibilidad de la conectividad exterior mediante Multi-WAN, identificando incidencias, limitaciones y desviaciones.
7. Documentar el entorno y las configuraciones necesarias para facilitar la reproducibilidad del experimento.

## Trazabilidad

La correspondencia definitiva **RQ → hipótesis → objetivo → prueba P01-P19 → evidencia → resultado** se cierra a partir de la batería final ejecutada. No se considera validada ninguna hipótesis a partir de resultados supuestos.
