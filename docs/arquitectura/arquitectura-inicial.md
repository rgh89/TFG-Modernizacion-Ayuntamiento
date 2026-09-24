# Arquitectura inicial

## 1. Descripción del escenario

El proyecto parte de un escenario ficticio pero representativo de un ayuntamiento de pequeño tamaño. La infraestructura se concentra en una única sede municipal y da servicio a aproximadamente 45 empleados distribuidos entre diferentes áreas administrativas y servicios municipales.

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

Los puestos de trabajo, impresoras, servidor y puntos de acceso comparten la infraestructura de switching de la sede. Los tres switches proporcionan conectividad a los distintos equipos y permiten representar una distribución física habitual en un edificio municipal con varias zonas de trabajo.

El servidor representa los recursos internos que requieren acceso desde determinados equipos corporativos. Su función concreta no constituye el objeto de estudio del TFG, ya que se utilizará principalmente como recurso de red para comprobar las políticas de comunicación definidas posteriormente.

## 3. Organización representativa

A efectos del diseño se consideran diferentes áreas funcionales dentro del ayuntamiento, como Secretaría y Registro, Intervención y Tesorería, Urbanismo y otros servicios municipales. Esta división permite representar usuarios con necesidades de acceso diferentes sin reproducir toda la estructura organizativa de una administración real.

La pertenencia a un departamento no implicará necesariamente la creación de una VLAN específica. La segmentación definitiva se establecerá posteriormente atendiendo a la función de los dispositivos, su nivel de confianza y las comunicaciones que necesiten realizar.

## 4. Situación inicial de la red

La situación de partida representa una infraestructura que ha crecido progresivamente y que dispone de una segmentación lógica limitada. Los distintos tipos de dispositivos comparten una red con escasa separación entre usuarios, recursos internos, elementos de infraestructura y accesos inalámbricos.

Esta situación no implica que todos los dispositivos puedan necesariamente utilizar todos los servicios, pero sí dificulta establecer de forma centralizada qué comunicaciones deben permitirse entre grupos de equipos con funciones diferentes.

El acceso inalámbrico presenta igualmente una separación insuficiente entre los dispositivos corporativos y los usuarios invitados. Esto dificulta aplicar políticas diferenciadas y garantizar que los dispositivos no corporativos dispongan únicamente de los accesos previstos.

## 5. Limitaciones identificadas

A partir del escenario inicial se identifican las siguientes limitaciones principales:

- Segmentación lógica insuficiente entre distintos tipos de dispositivos y usuarios.
- Ausencia de una política explícita que determine qué segmentos pueden comunicarse entre sí.
- Dificultad para restringir las comunicaciones hacia los recursos internos en función del tipo de dispositivo o acceso.
- Separación insuficiente entre el acceso inalámbrico corporativo y el destinado a invitados.
- Menor capacidad para aplicar políticas de red diferenciadas y comprobar su cumplimiento.

Estas limitaciones constituyen el punto de partida del proyecto y justifican el diseño de una nueva arquitectura de red.

## 6. Alcance de la mejora

La propuesta se centrará exclusivamente en la infraestructura de comunicaciones. Se estudiará la segmentación lógica mediante VLAN, la utilización de enlaces troncales entre switches gestionables, el control de las comunicaciones mediante firewall y la separación entre los accesos inalámbricos corporativo y de invitados.

Quedan fuera del alcance de esta fase la implantación de Active Directory, políticas de grupo, almacenamiento compartido, copias de seguridad, acceso remoto mediante VPN, interconexión entre varias sedes y un proceso completo de adecuación al Esquema Nacional de Seguridad.

La arquitectura propuesta se validará posteriormente en un laboratorio virtualizado mediante una matriz de comunicaciones y un conjunto de pruebas reproducibles que permitan comparar el comportamiento esperado con el observado.
