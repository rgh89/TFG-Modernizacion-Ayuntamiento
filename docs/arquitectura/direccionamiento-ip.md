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
| 90 | WIFI_PUBLICA | 192.168.90.0/24 | 255.255.255.0 | 192.168.90.1 |
| 100 | DMZ | 192.168.100.0/24 | 255.255.255.0 | 192.168.100.1 |

## 3. Puertas de enlace

La dirección .1 de cada subred se reservará como puerta de enlace predeterminada.

Estas interfaces constituirán el punto de entrada y salida de cada VLAN hacia el dispositivo encargado del encaminamiento y del control de las comunicaciones entre segmentos.

En la implementación prevista, el firewall asumirá esta función, permitiendo aplicar las políticas definidas en la matriz de comunicaciones.

## 4. Criterios de asignación

Aunque una subred /24 proporciona hasta 254 direcciones utilizables y el número de dispositivos del escenario es considerablemente inferior, se ha elegido este tamaño para mantener un esquema sencillo, legible y fácilmente reproducible.

La utilización de subredes /24 también permite mantener una correspondencia directa entre VLAN y direccionamiento, simplificando la configuración del laboratorio y la identificación de cada segmento durante las pruebas.

Las direcciones concretas de los equipos se asignarán de acuerdo con su función. En el escenario propuesto se mantendrá direccionamiento fijo para los puestos cableados y para los elementos de infraestructura. El servicio DHCP se utilizará únicamente en las VLAN WIFI_CORP y WIFI_PUBLICA, donde la movilidad y variabilidad de los clientes hace recomendable la asignación dinámica.

Los servidores, impresoras, switches y puntos de acceso dispondrán de direcciones estables. También se reservarán direcciones concretas para los equipos de Informática desde los que se permitirá la administración de la infraestructura.


## 5. Asignaciones fijas de infraestructura

### Servidores

| Equipo | Dirección IP | VLAN | Función |
| --- | --- | ---: | --- |
| SRV-DC01 | 192.168.50.10 | 50 | Active Directory y DNS |
| SRV-FS01 | 192.168.50.11 | 50 | Servicio de ficheros SMB/Samba |
| SRV-WEB01 | 192.168.100.10 | 100 | Servicio web HTTP/HTTPS en DMZ |

### Gestión de red

| Equipo | Dirección IP | VLAN |
| --- | --- | ---: |
| SW-CPD | 192.168.70.10 | 70 |
| SW-PBJ | 192.168.70.11 | 70 |
| SW-P1 | 192.168.70.12 | 70 |
| SW-P2 | 192.168.70.13 | 70 |
| AP-01 | 192.168.70.20 | 70 |
| AP-02 | 192.168.70.21 | 70 |
| AP-03 | 192.168.70.22 | 70 |
| AP-04 | 192.168.70.23 | 70 |

### Equipos de Informática

Dentro de la VLAN PLANTA_2 se reservarán las siguientes direcciones para los puestos autorizados a realizar tareas de administración:

| Equipo | Dirección IP | VLAN |
| --- | --- | ---: |
| PC-IT-01 | 192.168.30.10 | 30 |
| PC-IT-02 | 192.168.30.11 | 30 |

Estas direcciones podrán agruparse en el firewall dentro de un objeto o grupo denominado `INFORMATICA_ADMIN`. Las políticas de administración utilizarán estos orígenes específicos, evitando conceder acceso a la VLAN GESTION al resto de equipos de la planta 2.

### Impresoras

El diseño contempla direccionamiento fijo dentro de VLAN60. En el laboratorio final, el servicio representativo validado es `PRN-01` con `192.168.60.10/24`; el resto de direcciones siguientes pertenecen al diseño lógico y no implican que se hayan desplegado cinco impresoras virtuales:

| Equipo | Dirección IP |
| --- | --- |
| PRN-PB-01 | 192.168.60.10 |
| PRN-REG-01 | 192.168.60.11 |
| PRN-POL-01 | 192.168.60.12 |
| PRN-P1-01 | 192.168.60.13 |
| PRN-P2-01 | 192.168.60.14 |

## 6. DHCP

El firewall proporcionará DHCP únicamente a las redes inalámbricas:

| VLAN | Red | Rango DHCP propuesto |
| ---: | --- | --- |
| 80 - WIFI_CORP | 192.168.80.0/24 | 192.168.80.50 - 192.168.80.200 |
| 90 - WIFI_PUBLICA | 192.168.90.0/24 | 192.168.90.50 - 192.168.90.250 |

Las VLAN cableadas no dispondrán de un ámbito DHCP dentro del alcance del proyecto. Esta decisión simplifica el escenario y permite mantener identificados los equipos utilizados en las pruebas.

## 7. Direccionamiento del laboratorio

El laboratorio no reproducirá los aproximadamente 45 puestos del escenario completo. Se desplegarán únicamente los clientes representativos necesarios para validar las comunicaciones entre las diferentes VLAN.

Cada equipo de prueba utilizará una dirección perteneciente a la subred correspondiente al segmento que representa. Esto permitirá ejecutar las pruebas de conectividad y control de acceso sin modificar el diseño lógico de la infraestructura propuesta.

Las direcciones concretas utilizadas por los equipos virtuales se documentarán durante la implementación para garantizar la reproducibilidad de las pruebas.

## 8. Consideraciones

Las redes utilizadas pertenecen al espacio de direcciones IPv4 privadas y están destinadas exclusivamente a la infraestructura interna del escenario.

El acceso a Internet se realizará a través del firewall y del equipo del operador. La traducción de direcciones necesaria para la salida a Internet se configurará en la fase de implementación.

Este plan de direccionamiento, junto con la matriz de comunicaciones y la topología física, constituye la referencia para configurar el laboratorio y documentar las pruebas.


## 8. Redes auxiliares del laboratorio

Además del direccionamiento municipal se utilizan redes que no deben confundirse con las VLAN de producción:

- WAN principal de laboratorio: 172.16.250.0/24 mediante VMnet8.
- WAN de respaldo observada durante la validación: 10.99.28.0/24 mediante la red VMware `WAN_BACKUP`, configurada en puente sobre el adaptador Wi-Fi físico del anfitrión.
- WireGuard: 10.10.100.0/24, con OPNsense 10.10.100.1 y cliente representativo 10.10.100.2.
- VMnet1 se utiliza como red auxiliar de laboratorio y queda separada conceptualmente de VLAN70 GESTION.
