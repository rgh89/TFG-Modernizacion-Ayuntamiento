# 1. Introducción

## 1.1 Motivación y contexto

El presente TFG parte de un escenario representativo de un ayuntamiento cuya infraestructura de red presenta una segmentación lógica limitada. Se propone una arquitectura basada en VLAN, switches gestionables y un firewall encargado de controlar las comunicaciones entre los diferentes segmentos y el acceso a Internet, incluyendo la separación de las redes inalámbricas corporativa y de invitados.

La elección del proyecto responde tanto a su aplicación práctica en entornos reales como al interés por **profundizar en el ámbito de las redes de comunicaciones**. El trabajo permite aplicar y ampliar conocimientos sobre segmentación, switching, enlaces troncales, etiquetado IEEE 802.1Q, routing inter-VLAN, redes inalámbricas, políticas de firewall y análisis de tráfico. El propósito no es únicamente aprender a configurar dispositivos, sino comprender con mayor profundidad qué ocurre con las comunicaciones, cómo recorren la infraestructura y por qué una configuración permite o bloquea determinado tráfico.

El laboratorio se utiliza también como entorno de experimentación: ante una incidencia se puede observar el recorrido del tráfico, formular una hipótesis, comprobarla mediante herramientas de diagnóstico y validar el resultado. Esta motivación formativa complementa, pero no sustituye, el objetivo técnico y experimental del TFG.

## 1.2 Estado del arte

Las VLAN constituyen uno de los principales mecanismos de segmentación lógica. IEEE 802.1Q permite que una infraestructura física soporte diferentes redes lógicas y que estas se extiendan mediante enlaces troncales. La segmentación debe complementarse con mecanismos de encaminamiento y filtrado; los firewalls permiten aplicar políticas sobre los flujos entre redes. Las redes inalámbricas requieren asimismo diferenciar los accesos corporativos y de invitados. La virtualización proporciona un entorno controlado para implementar y validar estas arquitecturas.

En el contexto de las administraciones públicas españolas, las orientaciones del CCN refuerzan la importancia de organizar y controlar las infraestructuras, aunque este TFG no pretende realizar una adecuación al ENS.

## 1.3 Gap y objetivos

La existencia de tecnologías consolidadas no determina automáticamente cómo deben combinarse en una infraestructura municipal concreta. El trabajo aborda esta diferencia mediante un escenario representativo, una matriz previa de comunicaciones y una validación experimental.

**Pregunta principal:** ¿En qué medida una arquitectura basada en VLAN, switches gestionables y políticas de firewall permite segmentar una red municipal y garantizar que las comunicaciones se ajusten a una política previamente definida, incluyendo la separación entre el acceso inalámbrico corporativo y el de invitados?

### Objetivo general

Diseñar, implementar y validar una arquitectura de red segmentada para un entorno municipal, comprobando mediante un laboratorio virtualizado que las comunicaciones permitidas y restringidas se corresponden con los requisitos definidos previamente.

### Objetivos específicos

1. Analizar el escenario municipal e identificar usuarios, dispositivos y servicios.
2. Diseñar la arquitectura lógica mediante VLAN y direccionamiento.
3. Definir una matriz previa de comunicaciones permitidas y restringidas.
4. Implementar VLAN y enlaces troncales y verificar su propagación.
5. Configurar el firewall y validar flujos autorizados y restringidos.
6. Separar el acceso inalámbrico corporativo y de invitados.
7. Desplegar un laboratorio virtualizado representativo.
8. Documentar y analizar los resultados esperados frente a los observados.