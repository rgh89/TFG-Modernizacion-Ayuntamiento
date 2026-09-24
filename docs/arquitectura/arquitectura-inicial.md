# Arquitectura inicial

## 1. Descripción del escenario

El proyecto parte de un escenario ficticio pero representativo de un ayuntamiento de pequeño tamaño. La infraestructura se concentra en una única sede municipal y da servicio a aproximadamente 45 empleados distribuidos entre diferentes áreas administrativas y servicios municipales.

El edificio se organiza en varias plantas y zonas de trabajo. Esta distribución física permitirá representar una infraestructura en la que distintos departamentos se conectan a diferentes switches, mientras que la segmentación lógica mediante VLAN puede mantenerse a través de enlaces troncales entre ellos.

El objetivo de definir este escenario no es reproducir de forma exacta una entidad local concreta, sino disponer de un entorno suficientemente realista sobre el que diseñar, implementar y validar una arquitectura de red segmentada en condiciones controladas.

## 2. Infraestructura de partida

Para el escenario inicial se considera la siguiente infraestructura de comunicaciones:

| Elemento | Cantidad aproximada |
| --- | ---: |
| Empleados | 45 |
| Sedes | 1 |
| Switches gestionables | 3 |
| Puntos de acceso inalámbrico | 4 |
| Impresoras de red | 5 |
| Servidor | 1 |
| Firewall | 1 |
| Router/ONT del operador | 1 |

Los puestos de trabajo, impresoras, servidor y puntos de acceso comparten la infraestructura de switching de la sede. Los tres switches proporcionan conectividad a las distintas plantas y zonas del edificio.

El servidor representa los recursos internos que requieren acceso desde determinados equipos corporativos. Su función concreta no constituye el objeto de estudio del TFG, ya que se utilizará principalmente como recurso de red para comprobar las políticas de comunicación definidas posteriormente.

## 3. Distribución física y organizativa

A efectos del proyecto se establece una distribución representativa de los departamentos municipales:

### Planta baja

Zona principalmente orientada a la atención al ciudadano:

- Registro.
- Tributos y Recaudación.
- Puestos de atención al ciudadano.

### Planta primera

Zona destinada principalmente a gestión administrativa:

- Secretaría y Alcaldía.
- Intervención y Tesorería.
- Recursos Humanos.

### Planta segunda

Zona destinada a servicios técnicos:

- Urbanismo.
- Informática.

### Zona de Policía Local

La Policía Local se considera una zona diferenciada dentro de la misma sede municipal. Sus equipos pertenecerán a un segmento lógico independiente debido a las características particulares del servicio.

Esta distribución permite relacionar la organización física del edificio con la infraestructura de switching sin hacer depender la segmentación lógica de la ubicación física de los equipos. Las VLAN podrán estar disponibles en los switches que las necesiten mediante enlaces troncales IEEE 802.1Q.

## 4. Criterio de segmentación previsto

La futura arquitectura combinará dos criterios de segmentación.

Por una parte, los puestos de usuario se separarán de acuerdo con el departamento o función municipal al que pertenezcan. Se contemplarán inicialmente segmentos diferenciados para Secretaría, Registro, Intervención, Recursos Humanos, Tributos, Urbanismo, Policía Local e Informática.

Por otra parte, determinados elementos de la infraestructura dispondrán de segmentos funcionales independientes. Se diferenciarán los servidores, las impresoras, la gestión de los dispositivos de red y los accesos inalámbricos corporativo y de invitados.

Se distinguirá expresamente entre la red de Informática y la red de Gestión. La primera corresponderá a los puestos de trabajo habituales del personal técnico, mientras que la segunda estará reservada a las interfaces y elementos utilizados para administrar la infraestructura de comunicaciones. El acceso desde Informática hacia Gestión deberá estar controlado mediante las políticas definidas posteriormente.

La definición definitiva de identificadores de VLAN, direccionamiento IP y comunicaciones permitidas se realizará en documentos específicos durante la fase de diseño.

## 5. Situación inicial de la red

La situación de partida representa una infraestructura que ha crecido progresivamente y que dispone de una segmentación lógica limitada. Los distintos tipos de dispositivos comparten una red con escasa separación entre departamentos, recursos internos, impresoras, elementos de infraestructura y accesos inalámbricos.

Esta situación no implica que todos los dispositivos puedan necesariamente utilizar todos los servicios, pero sí dificulta establecer de forma centralizada qué comunicaciones deben permitirse entre grupos de equipos con funciones diferentes.

El acceso inalámbrico presenta igualmente una separación insuficiente entre los dispositivos corporativos y los usuarios invitados. Esto dificulta aplicar políticas diferenciadas y garantizar que los dispositivos no corporativos dispongan únicamente de los accesos previstos.

## 6. Limitaciones identificadas

A partir del escenario inicial se identifican las siguientes limitaciones principales:

- Segmentación lógica insuficiente entre departamentos y tipos de dispositivos.
- Ausencia de una separación específica para los elementos de gestión de la infraestructura.
- Ausencia de una política explícita que determine qué segmentos pueden comunicarse entre sí.
- Dificultad para restringir las comunicaciones hacia servidores e impresoras en función del origen.
- Separación insuficiente entre el acceso inalámbrico corporativo y el destinado a invitados.
- Menor capacidad para aplicar políticas de red diferenciadas y comprobar su cumplimiento.

Estas limitaciones constituyen el punto de partida del proyecto y justifican el diseño de una nueva arquitectura de red.

## 7. Alcance de la mejora

La propuesta se centrará en la infraestructura de comunicaciones. Se estudiará la segmentación lógica mediante VLAN, la utilización de enlaces troncales entre switches gestionables, el control de las comunicaciones mediante firewall y la separación entre los accesos inalámbricos corporativo y de invitados.

Quedan fuera del alcance de esta fase la implantación de Active Directory, políticas de grupo, almacenamiento compartido, copias de seguridad, acceso remoto mediante VPN, interconexión entre varias sedes y un proceso completo de adecuación al Esquema Nacional de Seguridad.

La arquitectura propuesta se validará posteriormente en un laboratorio virtualizado mediante una matriz de comunicaciones y un conjunto de pruebas reproducibles que permitan comparar el comportamiento esperado con el observado.
