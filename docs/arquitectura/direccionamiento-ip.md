# Plan de direccionamiento IP

## 1. Objetivo

El direccionamiento IP de la arquitectura se ha definido de forma coherente con la segmentación mediante VLAN establecida para la red municipal.

Se utilizará el espacio de direccionamiento privado 192.168.0.0/16, asignando una subred /24 independiente a cada VLAN. Para facilitar la administración, identificación y resolución de incidencias, el tercer octeto de cada subred coincidirá con el identificador de su VLAN.

De este modo, por ejemplo, la VLAN 30 utilizará la red 192.168.30.0/24 y la VLAN 70 utilizará la red 192.168.70.0/24.

## 2. Plan de direccionamiento

| VLAN ID | Nombre | Red | Máscara | Gateway |
| ---: | --- | --- | --- | --- |
| 10 | PLANTA_BAJA | 192.168.10.0/24 | 255.255.255.0 | 192.168.10.1 |
| 20 | PLANTA_1 | 192.168.20.0/24 | 255.255.255.0 | 192.168.20.1 |
| 30 | PLANTA_2 | 192.168.30.0/24 | 255.255.255.0 | 192.168.30.1 |
| 40 | POLICIA | 192.168.40.0/24 | 255.255.255.0 | 192.168.40.1 |
| 50 | SERVIDORES | 192.168.50.0/24 | 255.255.255.0 | 192.168.50.1 |
| 60 | IMPRESORAS | 192.168.60.0/24 | 255.255.255.0 | 192.168.60.1 |
| 70 | GESTION | 192.168.70.0/24 | 255.255.255.0 | 192.168.70.1 |
| 80 | WIFI_CORP | 192.168.80.0/24 | 255.255.255.0 | 192.168.80.1 |
| 90 | WIFI_INVITADOS | 192.168.90.0/24 | 255.255.255.0 | 192.168.90.1 |

## 3. Puertas de enlace

La dirección .1 de cada subred se reservará como puerta de enlace predeterminada.

Estas interfaces constituirán el punto de entrada y salida de cada VLAN hacia el dispositivo encargado del encaminamiento y del control de las comunicaciones entre segmentos.

En la implementación prevista, el firewall asumirá esta función, permitiendo aplicar las políticas definidas en la matriz de comunicaciones.

## 4. Criterios de asignación

Aunque una subred /24 proporciona hasta 254 direcciones utilizables y el número de dispositivos del escenario es considerablemente inferior, se ha elegido este tamaño para mantener un esquema sencillo, legible y fácilmente reproducible.

La utilización de subredes /24 también permite mantener una correspondencia directa entre VLAN y direccionamiento, simplificando la configuración del laboratorio y la identificación de cada segmento durante las pruebas.

Las direcciones concretas de los equipos se asignarán de acuerdo con su función. Los elementos que requieran una dirección estable, como servidores, impresoras o interfaces de gestión, utilizarán direcciones previamente definidas o reservadas. Los equipos de usuario y clientes inalámbricos podrán utilizar rangos dinámicos cuando resulte necesario para la implementación del laboratorio.

## 5. Direccionamiento del laboratorio

El laboratorio no reproducirá los aproximadamente 45 puestos del escenario completo. Se desplegarán únicamente los clientes representativos necesarios para validar las comunicaciones entre las diferentes VLAN.

Cada equipo de prueba utilizará una dirección perteneciente a la subred correspondiente al segmento que representa. Esto permitirá ejecutar las pruebas de conectividad y control de acceso sin modificar el diseño lógico de la infraestructura propuesta.

Las direcciones concretas utilizadas por los equipos virtuales se documentarán durante la implementación para garantizar la reproducibilidad de las pruebas.

## 6. Consideraciones

Las redes utilizadas pertenecen al espacio de direcciones IPv4 privadas y están destinadas exclusivamente a la infraestructura interna del escenario.

El acceso a Internet se realizará a través del firewall y del equipo del operador. La traducción de direcciones necesaria para la salida a Internet se configurará en la fase de implementación.

La definición de estas subredes constituye la base para la siguiente fase del diseño: la elaboración de la matriz de comunicaciones permitidas y restringidas entre VLAN.
