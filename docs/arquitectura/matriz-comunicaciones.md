# Matriz de comunicaciones

## 1. Objetivo

La matriz de comunicaciones define los flujos que deben estar permitidos o bloqueados entre los diferentes segmentos de la red municipal antes de configurar el firewall.

El criterio general de diseño será denegar por defecto las comunicaciones entre VLAN y habilitar únicamente los flujos necesarios para la prestación de los servicios definidos. Esta matriz servirá posteriormente como referencia para configurar las políticas del FortiGate y para diseñar las pruebas de validación del laboratorio.

## 2. Servicios de infraestructura

El escenario parte de la existencia previa de servicios corporativos de Active Directory, DNS y almacenamiento compartido. Para reproducir estos servicios en el laboratorio, el servidor físico del CPD se reutilizará como plataforma de virtualización y alojará dos máquinas virtuales dentro de la VLAN 50 - SERVIDORES:

| Equipo | Sistema | VLAN | Dirección IP | Servicios previstos |
| --- | --- | --- | --- | --- |
| SRV-DC01 | Windows Server | 50 - SERVIDORES | 192.168.50.10 | Active Directory Domain Services y DNS |
| SRV-FS01 | Linux Server | 50 - SERVIDORES | 192.168.50.11 | SMB/Samba |

Active Directory, DNS y el servicio de archivos se consideran servicios preexistentes del Ayuntamiento. En el laboratorio se reproducirán únicamente con la configuración necesaria para validar que la nueva segmentación y las políticas del firewall mantienen los accesos corporativos requeridos. Su implantación, migración y administración detallada no constituyen objetos de evaluación específicos del TFG.

Los segmentos corporativos podrán utilizar los servicios necesarios de SRV-DC01 y SRV-FS01, mientras que la red de invitados no tendrá acceso a ellos. La administración de ambos servidores quedará reservada a los equipos autorizados de Informática.

## 3. Equipos autorizados de Informática

Informática forma parte de la VLAN 30 - PLANTA_2 junto con Urbanismo. Por este motivo, los privilegios administrativos no se concederán a toda la VLAN.

Se reservarán direcciones concretas para los equipos técnicos, por ejemplo:

| Equipo | Dirección IP |
| --- | --- |
| PC-IT-01 | 192.168.30.10 |
| PC-IT-02 | 192.168.30.11 |

Estas direcciones podrán agruparse en el firewall mediante un objeto denominado INFORMATICA_ADMIN. La asignación definitiva se confirmará durante la implementación.

## 4. Matriz de comunicaciones

| Origen | Destino | Servicio | Política |
| --- | --- | --- | --- |
| PLANTA_BAJA | SRV-DC01 / SRV-FS01 | DNS + SMB | PERMITIR |
| PLANTA_1 | SRV-DC01 / SRV-FS01 | DNS + SMB | PERMITIR |
| PLANTA_2 | SRV-DC01 / SRV-FS01 | DNS + SMB | PERMITIR |
| POLICIA | SRV-DC01 / SRV-FS01 | DNS + SMB | PERMITIR |
| WIFI_CORP | SRV-DC01 / SRV-FS01 | DNS + SMB | PERMITIR |
| WIFI_INVITADOS | SRV-DC01 / SRV-FS01 | Cualquier servicio | BLOQUEAR |
| PLANTA_BAJA | IMPRESORAS | Protocolos de impresión | PERMITIR |
| PLANTA_1 | IMPRESORAS | Protocolos de impresión | PERMITIR |
| PLANTA_2 | IMPRESORAS | Protocolos de impresión | PERMITIR |
| POLICIA | IMPRESORAS | Protocolos de impresión | PERMITIR |
| WIFI_CORP | IMPRESORAS | Protocolos de impresión | PERMITIR |
| Usuarios no administrativos | IMPRESORAS | HTTP/HTTPS de administración | BLOQUEAR |
| INFORMATICA_ADMIN | IMPRESORAS | HTTP/HTTPS de administración | PERMITIR |
| INFORMATICA_ADMIN | GESTION | HTTPS/SSH/ICMP | PERMITIR |
| Resto de usuarios | GESTION | Cualquier servicio | BLOQUEAR |
| WIFI_CORP | GESTION | Cualquier servicio | BLOQUEAR |
| WIFI_INVITADOS | GESTION | Cualquier servicio | BLOQUEAR |
| PLANTA_BAJA | PLANTA_1 / PLANTA_2 / POLICIA | Tráfico directo | BLOQUEAR |
| PLANTA_1 | PLANTA_BAJA / PLANTA_2 / POLICIA | Tráfico directo | BLOQUEAR |
| PLANTA_2 | PLANTA_BAJA / PLANTA_1 / POLICIA | Tráfico directo | BLOQUEAR |
| POLICIA | PLANTA_BAJA / PLANTA_1 / PLANTA_2 | Tráfico directo | BLOQUEAR |
| WIFI_CORP | VLAN cableadas de usuarios | Tráfico directo a equipos | BLOQUEAR |
| WIFI_INVITADOS | Redes internas | Cualquier servicio | BLOQUEAR |
| PLANTA_BAJA | Internet | Servicios necesarios | PERMITIR |
| PLANTA_1 | Internet | Servicios necesarios | PERMITIR |
| PLANTA_2 | Internet | Servicios necesarios | PERMITIR |
| POLICIA | Internet | Servicios necesarios | PERMITIR |
| WIFI_CORP | Internet | Servicios necesarios | PERMITIR |
| WIFI_INVITADOS | Internet | Navegación y servicios necesarios | PERMITIR |

## 5. Acceso a impresoras

Los usuarios corporativos podrán utilizar los protocolos necesarios para imprimir, pero no podrán acceder a las interfaces web de administración de las impresoras.

Los equipos incluidos en INFORMATICA_ADMIN podrán acceder además mediante HTTP/HTTPS para realizar tareas de configuración y mantenimiento.

Los protocolos concretos de impresión, como RAW/JetDirect, IPP o LPR, se determinarán durante la implementación en función de los dispositivos representados en el laboratorio.

## 6. Red de gestión

La VLAN 70 - GESTION estará reservada para las interfaces de administración de la infraestructura.

Se prevé inicialmente el siguiente direccionamiento:

| Dispositivo | Dirección IP |
| --- | --- |
| SW-CPD | 192.168.70.10 |
| SW-PB | 192.168.70.11 |
| SW-P1 | 192.168.70.12 |
| SW-P2 | 192.168.70.13 |
| AP-01 | 192.168.70.20 |
| AP-02 | 192.168.70.21 |
| AP-03 | 192.168.70.22 |
| AP-04 | 192.168.70.23 |

La dirección o interfaz utilizada para administrar el FortiGate se concretará durante el diseño de la topología y la implementación del laboratorio.

El acceso a estos elementos quedará reservado a INFORMATICA_ADMIN mediante los servicios administrativos que resulten necesarios.

## 7. Redes inalámbricas

La red WIFI_CORP podrá acceder a Internet, utilizar DNS en SRV-DC01 y SMB en SRV-FS01 y acceder a los servicios de impresión autorizados. No podrá administrar la infraestructura ni iniciar comunicaciones directas contra los puestos de las VLAN cableadas.

La red WIFI_INVITADOS dispondrá únicamente de los servicios necesarios para el acceso a Internet. No podrá acceder a SRV-DC01, SRV-FS01, impresoras, interfaces de gestión ni al resto de redes internas.

El servicio DHCP se utilizará en las redes WIFI_CORP y WIFI_INVITADOS. Los detalles de los rangos dinámicos se definirán durante la implementación.

## 8. Criterio para la implementación

Las reglas descritas en este documento se trasladarán posteriormente a políticas de firewall. Las políticas específicas de permiso se situarán antes de las reglas generales de denegación para garantizar que únicamente se habiliten los flujos expresamente definidos.

La matriz se utilizará también para preparar pruebas positivas y negativas. De esta forma se comprobará no solo que los servicios autorizados funcionan, sino también que los accesos no autorizados permanecen bloqueados.
