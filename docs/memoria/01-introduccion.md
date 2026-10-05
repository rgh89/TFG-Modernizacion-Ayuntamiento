# 1. Introducción

## 1.1 Contexto y motivación

Las redes de comunicaciones constituyen una infraestructura esencial para el funcionamiento diario de una administración local. Puestos de trabajo, servidores, impresoras, dispositivos de gestión y accesos inalámbricos comparten recursos y necesitan comunicarse, pero no todos ellos requieren el mismo nivel de acceso ni deben pertenecer al mismo dominio lógico.

Este TFG estudia un escenario representativo de un ayuntamiento de tamaño reducido cuya infraestructura de partida presenta una segmentación lógica insuficiente. Sobre este escenario se diseña e implementa una arquitectura basada en VLAN, switching gestionado y un firewall OPNsense encargado del encaminamiento y del control de las comunicaciones entre segmentos.

La elección del proyecto responde a su aplicación práctica y al interés por profundizar en redes de comunicaciones. El laboratorio permite estudiar de forma controlada VLAN, enlaces troncales IEEE 802.1Q, routing inter-VLAN, políticas de firewall, redes inalámbricas y servicios corporativos representativos.

## 1.2 Planteamiento como investigación aplicada

El trabajo se desarrolla como **TFG Tipo B — Investigación aplicada**. Por ello, la infraestructura implementada no se presenta únicamente como un producto técnico, sino como un entorno experimental sobre el que se contrastan preguntas e hipótesis previamente definidas.

El proceso parte de una política esperada de comunicaciones, implementa una solución técnica y posteriormente ejecuta una batería reproducible de pruebas. Para cada prueba se comparará el resultado esperado con el observado y se conservará una evidencia asociada.

De esta forma, el laboratorio permite responder no solo a cómo se configura la infraestructura, sino también a si la solución propuesta cumple experimentalmente los requisitos de segmentación, conectividad y aislamiento definidos.

## 1.3 Problema de estudio

Una red con segmentación insuficiente dificulta la aplicación de políticas diferenciadas entre usuarios, servidores, impresoras, administración y accesos inalámbricos. La modernización propuesta busca separar estos ámbitos sin impedir los servicios que legítimamente necesitan los usuarios.

El problema de investigación consiste, por tanto, en determinar hasta qué punto una arquitectura segmentada y controlada centralmente puede hacer cumplir una política municipal de comunicaciones en un entorno reproducible.

La pregunta principal, las preguntas RQ1-RQ3, las hipótesis H1-H3 y los objetivos se desarrollan en el capítulo 3 para mantener una trazabilidad explícita entre planteamiento, experimento y resultados.

## 1.4 Alcance

El alcance comprende el diseño y validación de la red local municipal: segmentación VLAN, switching gestionado, trunks 802.1Q, routing inter-VLAN, filtrado mediante OPNsense, redes Wi-Fi corporativa y pública y servicios corporativos representativos.

Active Directory, DNS y Samba se incorporan como servicios auxiliares para comprobar que la segmentación mantiene disponibles los recursos autorizados. No constituyen por sí mismos el objeto de investigación.

Quedan fuera del alcance principal el análisis formal MAGERIT, la adecuación completa al ENS, SIEM, IDS/IPS, hardening exhaustivo y otros controles avanzados de ciberseguridad. Estas materias podrán plantearse como continuidad futura sin desviar el objeto experimental de este TFG.
