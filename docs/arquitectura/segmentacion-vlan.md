# Diseño de segmentación mediante VLAN

## 1. Objetivo

La arquitectura propuesta utilizará redes virtuales (VLAN) para separar lógicamente los puestos de trabajo, los recursos internos y los distintos tipos de acceso presentes en la infraestructura municipal.

La segmentación combinará dos criterios:

- Segmentación de los puestos de usuario según su planta o zona de trabajo.
- Segmentación funcional para servidores, impresoras, gestión de infraestructura y redes inalámbricas.

Las VLAN se transportarán entre los switches mediante enlaces troncales IEEE 802.1Q. El firewall será el elemento encargado de controlar las comunicaciones entre los distintos segmentos de acuerdo con una matriz de comunicaciones definida previamente.

## 2. VLAN definidas

| VLAN ID | Nombre | Finalidad |
| ---: | --- | --- |
| 10 | PLANTA_BAJA | Registro, Tributos/Recaudación y atención al ciudadano |
| 20 | PLANTA_1 | Secretaría/Alcaldía, Intervención/Tesorería y Recursos Humanos |
| 30 | PLANTA_2 | Urbanismo e Informática |
| 40 | POLICIA | Equipos de Policía Local |
| 50 | SERVIDORES | Servidores y recursos internos |
| 60 | IMPRESORAS | Impresoras conectadas a la red |
| 70 | GESTION | Gestión de switches, puntos de acceso, firewall y demás infraestructura |
| 80 | WIFI_CORP | Dispositivos conectados a la red Wi-Fi corporativa |
| 90 | WIFI_PUBLICA | Visitantes y dispositivos no corporativos |
| 100 | DMZ | Servicio web publicado y separado de las redes internas |

## 3. Segmentación por plantas

Los puestos de trabajo cableados se asignarán principalmente a una VLAN en función de su ubicación dentro del edificio.

La VLAN PLANTA_BAJA agrupará los puestos de Registro, Tributos/Recaudación y atención al ciudadano. La VLAN PLANTA_1 incluirá Secretaría/Alcaldía, Intervención/Tesorería y Recursos Humanos. La VLAN PLANTA_2 contendrá los puestos de Urbanismo e Informática.

Esta organización permite relacionar de forma sencilla la distribución física del edificio con la segmentación lógica, sin impedir que una VLAN pueda extenderse a más de un switch cuando sea necesario.

Policía Local dispondrá de una VLAN independiente, aunque forme parte de la misma sede municipal, para representar las necesidades diferenciadas de este servicio.

## 4. VLAN de servidores

La VLAN SERVIDORES estará destinada a los servidores y recursos internos utilizados durante el proyecto.

Los equipos de usuario no dispondrán de acceso general e indiscriminado a este segmento. Las comunicaciones permitidas desde las distintas VLAN se establecen posteriormente en la matriz de comunicaciones.

En el laboratorio se reproducen dos servicios corporativos auxiliares: SRV-DC01 (Active Directory y DNS) y SRV-FS01 (SMB/Samba), ambos en la VLAN 50. Además, SRV-WEB01 (192.168.100.10) se ubica en VLAN100 DMZ para validar publicación HTTP/HTTPS y aislamiento. Se utilizarán como recursos representativos para comprobar los accesos autorizados y los bloqueos definidos.

## 5. VLAN de impresoras

Las impresoras de red se situarán en la VLAN IMPRESORAS.

Esta separación evita que las impresoras formen parte directamente de las redes de usuarios y permite controlar desde qué segmentos pueden utilizarse. La matriz de comunicaciones determinará qué accesos se permiten hacia estos dispositivos.

## 6. VLAN de gestión

La VLAN GESTION estará reservada a la administración de la infraestructura de comunicaciones.

En este segmento se situarán las interfaces de gestión de switches, puntos de acceso, firewall y otros elementos de red que resulte necesario representar.

El acceso a esta VLAN estará restringido. Aunque los puestos del personal de Informática se encuentren físicamente en la planta segunda y pertenezcan a PLANTA_2, únicamente los equipos o comunicaciones administrativas expresamente autorizados podrán acceder a los elementos de GESTION.

## 7. Redes inalámbricas

Se establecerán dos segmentos inalámbricos diferenciados.

### Wi-Fi corporativa

La VLAN WIFI_CORP estará destinada a dispositivos corporativos autorizados. Podrá disponer de acceso a determinados recursos internos según las políticas establecidas en el firewall.

### Wi-Fi de invitados

La VLAN WIFI_PUBLICA estará destinada a visitantes y dispositivos no corporativos. Su finalidad será proporcionar acceso a Internet manteniendo el aislamiento respecto de los recursos internos del ayuntamiento.

## 8. Distribución física y switching

La infraestructura dispondrá de cuatro switches gestionables: un switch principal de distribución situado en el CPD y tres switches de acceso, uno por cada planta del edificio.

Los enlaces entre el switch del CPD y los switches de acceso se configurarán como trunks IEEE 802.1Q y transportarán únicamente las VLAN necesarias en cada planta. De este modo, la pertenencia de un dispositivo a una VLAN dependerá de la configuración lógica de su puerto o acceso y no exclusivamente del switch al que esté conectado.

Como ejemplo, en la segunda planta podrán coexistir en un mismo switch puestos de Urbanismo e Informática pertenecientes a PLANTA_2, una impresora perteneciente a IMPRESORAS y un punto de acceso que transporte las redes WIFI_CORP y WIFI_PUBLICA.

La asignación de VLAN a cada enlace troncal y a los principales tipos de puerto se documenta en `topologia-fisica.md`.

## 9. Control de comunicaciones

La segmentación mediante VLAN proporciona separación lógica, pero las comunicaciones entre los diferentes segmentos serán controladas por el firewall.

La política se deriva de una matriz de comunicaciones permitidas y restringidas. Para cada flujo relevante se establecerán el segmento de origen, el segmento de destino y el comportamiento esperado.

Esta matriz constituirá la referencia tanto para configurar las políticas del firewall como para diseñar posteriormente las pruebas experimentales del proyecto.

## 10. Relación con el resto del diseño

El esquema de direccionamiento se documenta en `direccionamiento-ip.md`, la matriz de flujos permitidos y bloqueados en `matriz-comunicaciones.md` y la distribución física, trunks y puertos en `topologia-fisica.md`. Estos documentos constituyen conjuntamente la referencia para la implementación del laboratorio.
