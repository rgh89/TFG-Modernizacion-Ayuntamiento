# Arquitectura inicial

## 1. Descripción del escenario

El proyecto parte de un escenario ficticio pero representativo de un ayuntamiento de pequeño tamaño. La infraestructura se concentra en una única sede municipal y da servicio a aproximadamente 45 empleados distribuidos entre diferentes áreas administrativas y servicios municipales.

El edificio se organiza en varias plantas y zonas de trabajo. Esta distribución física permitirá representar una infraestructura en la que distintos departamentos se conectan a diferentes switches, mientras que la segmentación lógica mediante VLAN puede mantenerse a través de enlaces troncales entre ellos.

El objetivo de definir este escenario no es reproducir de forma exacta una entidad local concreta, sino disponer de un entorno suficientemente realista sobre el que diseñar, implementar y validar una arquitectura de red segmentada en condiciones controladas.

## 2. Contexto de la actuación

El Ayuntamiento ha previsto una partida presupuestaria destinada a la modernización de su infraestructura tecnológica, con el objetivo de renovar determinados elementos de comunicaciones y mejorar la organización, segmentación y control de la red interna.

Esta actuación se plantea además como una primera fase dentro de un proceso más amplio de mejora de la seguridad de los sistemas municipales y de futura adecuación a los requisitos que resulten aplicables del Esquema Nacional de Seguridad (ENS). La reorganización de la infraestructura de red proporciona una base técnica sobre la que podrán abordarse posteriormente otras medidas organizativas y de seguridad.

Dentro de esta primera fase se propone revisar la arquitectura de comunicaciones, sustituir los switches existentes y los puntos de acceso inalámbrico, establecer una segmentación lógica mediante VLAN y separar los accesos inalámbricos corporativos y de invitados e incorporar un firewall como punto central para controlar las comunicaciones entre los distintos segmentos.

La sede dispone previamente de cableado estructurado **Cat 6** hacia los puestos de trabajo, impresoras, ubicaciones de los puntos de acceso y armarios de comunicaciones de las distintas plantas. La actuación no contempla un recableado integral del edificio, sino la reutilización de esta infraestructura física y de los enlaces de cobre existentes entre plantas.

El presente TFG se limita al diseño, implementación y validación de esta fase de infraestructura de red. Por tanto, no pretende realizar ni acreditar una adecuación completa al ENS, ya que dicho proceso requeriría un análisis y unas actuaciones de alcance superior.

## 3. Infraestructura de partida

| Elemento | Cantidad aproximada |
| --- | ---: |
| Empleados | 45 |
| Sedes | 1 |
| Switches existentes no gestionables o con capacidades insuficientes | 4 |
| Puntos de acceso inalámbrico | 4 |
| Impresoras de red | 5 |
| Servidor físico | 1 |
| Máquinas virtuales de servidor | 2 |
| Firewall existente / elemento perimetral a sustituir o renovar | 1 |
| Router/ONT del operador | 1 |

Como parte de la modernización se sustituirán los switches actuales, de tipo no gestionable o con capacidades insuficientes para la segmentación requerida, por nueva electrónica gestionable. También se sustituirán los puntos de acceso inalámbrico existentes, cuya capacidad de configuración y separación de redes es limitada, por nuevos AP gestionables. La arquitectura propuesta contará con un switch principal situado en el CPD y tres switches de acceso, uno para cada planta del edificio. Los puestos de trabajo, impresoras y puntos de acceso reutilizarán, con carácter general, el cableado estructurado existente y se conectarán a los nuevos switches de acceso, mientras que el servidor se conectará al switch del CPD.

El Ayuntamiento dispone previamente de servicios corporativos de Active Directory, DNS y almacenamiento compartido para dar servicio a los puestos de trabajo municipales. Estos servicios forman parte de la infraestructura existente antes de iniciar el proyecto de modernización de la red.

Para representar esta situación en el laboratorio, se reutilizará un servidor físico ubicado en el CPD, de características similares a un HPE ProLiant, como plataforma de virtualización. Sobre este equipo se reproducirán dos máquinas virtuales: un servidor Windows con Active Directory Domain Services y DNS, y un servidor Linux destinado al servicio de archivos mediante SMB/Samba.

La instalación realizada en el laboratorio tendrá únicamente el nivel de configuración necesario para reproducir los servicios ya existentes y validar las comunicaciones a través de la nueva arquitectura de red. La implantación, migración o evaluación detallada de Active Directory y del servicio de archivos no forma parte del alcance del TFG.

## 4. Distribución física y organizativa

### Planta baja

Zona principalmente orientada a la atención al ciudadano y que incluye también una zona diferenciada para Policía Local:

- Registro.
- Tributos y Recaudación.
- Puestos de atención al ciudadano.
- Zona de Policía Local.
- Switch de acceso de planta baja (SW-PBJ).
- AP-01 para la zona general.
- AP-04 para la zona de Policía Local.
- Una impresora general de planta.
- Una impresora de pequeño formato destinada a Registro.
- Una impresora propia para Policía Local.

### Planta primera

Zona destinada principalmente a gestión administrativa:

- Secretaría y Alcaldía.
- Intervención y Tesorería.
- Recursos Humanos.
- Switch de acceso de planta primera (SW-P1).
- AP-02.
- Una impresora general de planta.

### Planta segunda

Zona destinada a servicios técnicos:

- Urbanismo.
- Informática.
- Switch de acceso de planta segunda (SW-P2).
- AP-03.
- Una impresora general de planta.
- CPD principal.

### CPD

El CPD se ubicará en la planta segunda, próximo al área de Informática. En él se concentrarán los principales elementos de comunicaciones y servicios de la sede:

- Router/ONT del operador.
- Firewall FortiGate.
- Switch principal de CPD.
- Servidor físico reutilizado como host de virtualización.
- Máquina virtual Windows Server que reproduce los servicios existentes de Active Directory Domain Services y DNS.
- Máquina virtual Linux que reproduce el servicio existente de archivos mediante SMB/Samba.

Desde el switch del CPD partirán los enlaces troncales hacia los tres switches de acceso de las plantas. El enlace entre el FortiGate y el switch del CPD transportará las VLAN necesarias para que el firewall actúe como puerta de enlace y punto de control de las comunicaciones entre segmentos.

### Zona de Policía Local

La Policía Local se ubicará físicamente en una zona diferenciada de la planta baja y sus equipos se conectarán al SW-PBJ. A pesar de compartir switch físico con Registro, Tributos/Recaudación y los puestos de atención al ciudadano, los equipos de Policía pertenecerán a la VLAN 40 - POLICIA.

La zona dispondrá de AP-04 y de una impresora propia. Esta distribución permite representar de forma práctica la independencia entre ubicación física y segmentación lógica: diferentes servicios conectados al mismo switch pueden permanecer separados mediante VLAN.

Esta distribución permite relacionar la organización física del edificio con la infraestructura de switching. La segmentación principal de los puestos de usuario seguirá la distribución por plantas, manteniendo segmentos específicos para aquellos elementos que, por su función, requieran un tratamiento diferenciado.

## 5. Criterio de segmentación previsto

La futura arquitectura combinará la distribución física por plantas con la separación funcional de determinados recursos.

Los puestos cableados de la planta baja formarán un segmento lógico; los de la planta primera, un segundo segmento; y los de la planta segunda, donde se encuentran Urbanismo e Informática, un tercer segmento. Policía Local dispondrá de un segmento independiente.

Adicionalmente, se establecerán segmentos específicos para servidores, impresoras, gestión de infraestructura, Wi-Fi corporativa y Wi-Fi de invitados.

La red de Gestión estará reservada a las interfaces y elementos utilizados para administrar switches, puntos de acceso, firewall y otros dispositivos de comunicaciones. Su acceso estará restringido y se controlará mediante las políticas definidas posteriormente.

La definición de identificadores de VLAN, direccionamiento IP y comunicaciones permitidas se recoge en los documentos específicos de diseño del repositorio.

## 6. Situación inicial de la red

La situación de partida representa una infraestructura que ha crecido progresivamente y que dispone de una segmentación lógica limitada. Los switches existentes son no gestionables o no proporcionan las capacidades necesarias para aplicar el diseño previsto, mientras que los puntos de acceso inalámbrico ofrecen opciones de configuración muy reducidas. Los distintos tipos de dispositivos comparten una red con escasa separación entre zonas de trabajo, recursos internos, impresoras, elementos de infraestructura y accesos inalámbricos.

Esta situación no implica que todos los dispositivos puedan necesariamente utilizar todos los servicios, pero sí dificulta establecer de forma centralizada qué comunicaciones deben permitirse entre grupos de equipos con funciones diferentes.

El acceso inalámbrico presenta igualmente una separación insuficiente entre los dispositivos corporativos y los usuarios invitados. Esto dificulta aplicar políticas diferenciadas y garantizar que los dispositivos no corporativos dispongan únicamente de los accesos previstos.

## 7. Limitaciones identificadas

- Switches existentes no gestionables o con capacidades insuficientes para implementar la segmentación prevista.
- Puntos de acceso inalámbrico con posibilidades de configuración y separación de redes limitadas.
- Segmentación lógica insuficiente entre las diferentes zonas y tipos de dispositivos.
- Ausencia de una separación específica para los elementos de gestión de la infraestructura.
- Ausencia de una política explícita que determine qué segmentos pueden comunicarse entre sí.
- Dificultad para restringir las comunicaciones hacia servidores e impresoras en función del origen.
- Separación insuficiente entre el acceso inalámbrico corporativo y el destinado a invitados.
- Menor capacidad para aplicar políticas de red diferenciadas y comprobar su cumplimiento.

Estas limitaciones constituyen el punto de partida del proyecto y justifican el diseño de una nueva arquitectura de red.

## 8. Alcance de la mejora

La propuesta se centrará en la infraestructura de comunicaciones e incluirá la sustitución de los switches y puntos de acceso existentes. Se estudiará la segmentación lógica mediante VLAN, la utilización de enlaces troncales entre switches gestionables, el control de las comunicaciones mediante firewall y la separación entre los accesos inalámbricos corporativo y de invitados.

Quedan fuera del alcance de esta fase la implantación de Active Directory, políticas de grupo, almacenamiento compartido, copias de seguridad, acceso remoto mediante VPN, interconexión entre varias sedes y un proceso completo de adecuación al Esquema Nacional de Seguridad.

La arquitectura propuesta se validará posteriormente en un laboratorio virtualizado mediante una matriz de comunicaciones y un conjunto de pruebas reproducibles que permitan comparar el comportamiento esperado con el observado.
