# Matriz de comunicaciones

## 1. Objetivo

La matriz de comunicaciones define los flujos que deben estar permitidos o bloqueados entre los diferentes segmentos de la red municipal antes de configurar el firewall.

El criterio general de diseño será denegar por defecto las comunicaciones entre VLAN y habilitar únicamente los flujos necesarios para la prestación de los servicios definidos. Esta matriz servirá posteriormente como referencia para configurar las políticas del OPNsense y para diseñar las pruebas de validación del laboratorio.

## 2. Servicios de infraestructura

El escenario parte de la existencia previa de servicios corporativos de Active Directory, DNS y almacenamiento compartido. Para reproducir estos servicios en el laboratorio, el servidor físico del CPD se reutilizará como plataforma de virtualización y alojará máquinas virtuales representativas. Los servicios internos principales se ubican en VLAN50:

| Equipo | Sistema | VLAN | Dirección IP | Servicios previstos |
| --- | --- | --- | --- | --- |
| SRV-DC01 | Windows Server | 50 - SERVIDORES | 192.168.50.10 | Active Directory Domain Services y DNS |
| SRV-FS01 | Linux Server | 50 - SERVIDORES | 192.168.50.11 | SMB/Samba |

La VLAN100 DMZ incorpora SRV-WEB01 (`192.168.100.10`) con HTTP/HTTPS. Las redes corporativas autorizadas pueden alcanzar el servicio web; la DMZ permanece separada de las redes internas salvo excepciones expresas. El acceso remoto WireGuard permite SMB únicamente hacia SRV-FS01, además de salida a Internet, y bloquea el acceso general a las VLAN internas.

Active Directory, DNS y el servicio de archivos se consideran servicios preexistentes del Ayuntamiento. En el laboratorio se reproducirán únicamente con la configuración necesaria para validar que la nueva segmentación y las políticas del firewall mantienen los accesos corporativos requeridos. Su implantación, migración y administración detallada no constituyen objetos de evaluación específicos del TFG.

Los segmentos corporativos podrán utilizar los servicios necesarios de SRV-DC01 y SRV-FS01, mientras que la red de invitados no tendrá acceso a ellos. La administración de ambos servidores quedará reservada a los equipos autorizados de Informática.

## 3. Equipos autorizados de Informática

Informática forma parte de la VLAN 30 - PLANTA_2 junto con Urbanismo. Por este motivo, los privilegios administrativos no se concederán a toda la VLAN.

Se reservarán direcciones concretas para los equipos técnicos, por ejemplo:

| Equipo | Dirección IP |
| --- | --- |
| PC-IT-01 | 192.168.30.10 |
| PC-IT-02 | 192.168.30.11 |

Estas direcciones se agruparán en el firewall mediante un objeto denominado `INFORMATICA_ADMIN`. La asignación queda fijada en el plan de direccionamiento del proyecto.

## 4. Matriz de comunicaciones

| Origen | Destino | Servicio | Política |
| --- | --- | --- | --- |
| PLANTA_BAJA | SRV-DC01 / SRV-FS01 | DNS + SMB | PERMITIR |
| PLANTA_1 | SRV-DC01 / SRV-FS01 | DNS + SMB | PERMITIR |
| PLANTA_2 | SRV-DC01 / SRV-FS01 | DNS + SMB | PERMITIR |
| POLICIA | SRV-DC01 / SRV-FS01 | DNS + SMB | PERMITIR |
| WIFI_CORP | SRV-DC01 / SRV-FS01 | DNS + SMB | PERMITIR |
| INFORMATICA_ADMIN | SRV-DC01 / SRV-FS01 | RDP/SSH + administración necesaria | PERMITIR |
| Resto de usuarios | SRV-DC01 / SRV-FS01 | Servicios administrativos | BLOQUEAR |
| WIFI_PUBLICA | SRV-DC01 / SRV-FS01 | Cualquier servicio | BLOQUEAR |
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
| WIFI_PUBLICA | GESTION | Cualquier servicio | BLOQUEAR |
| PLANTA_BAJA | PLANTA_1 / PLANTA_2 / POLICIA | Tráfico directo | BLOQUEAR |
| PLANTA_1 | PLANTA_BAJA / PLANTA_2 / POLICIA | Tráfico directo | BLOQUEAR |
| PLANTA_2 | PLANTA_BAJA / PLANTA_1 / POLICIA | Tráfico directo | BLOQUEAR |
| POLICIA | PLANTA_BAJA / PLANTA_1 / PLANTA_2 | Tráfico directo | BLOQUEAR |
| WIFI_CORP | VLAN cableadas de usuarios | Tráfico directo a equipos | BLOQUEAR |
| WIFI_PUBLICA | Redes internas | Cualquier servicio | BLOQUEAR |
| PLANTA_BAJA | Internet | Servicios necesarios | PERMITIR |
| PLANTA_1 | Internet | Servicios necesarios | PERMITIR |
| PLANTA_2 | Internet | Servicios necesarios | PERMITIR |
| POLICIA | Internet | Servicios necesarios | PERMITIR |
| WIFI_CORP | Internet | Servicios necesarios | PERMITIR |
| WIFI_PUBLICA | Internet | Navegación y servicios necesarios | PERMITIR |

## 5. Acceso a impresoras

Los usuarios corporativos podrán utilizar los protocolos necesarios para imprimir, pero no podrán acceder a las interfaces web de administración de las impresoras.

La VLAN60 segmenta los dispositivos de impresión por función y seguridad, no obliga a asociar cada impresora exclusivamente a los usuarios de su planta o departamento. Se mantiene como criterio a decidir antes del cierre si todos los segmentos corporativos autorizados podrán utilizar cualquier impresora/fotocopiadora de VLAN60 o si existirán preferencias/restricciones por departamento. Permitir contingencia cruzada puede mejorar la continuidad operativa cuando una fotocopiadora queda fuera de servicio, sin necesidad de permitir administración ni comunicaciones iniciadas indiscriminadamente desde VLAN60.

Los equipos incluidos en INFORMATICA_ADMIN podrán acceder además mediante HTTP/HTTPS para realizar tareas de configuración y mantenimiento.

Para la validación se utilizará como referencia **RAW/JetDirect (TCP 9100)** como protocolo de impresión. Si el dispositivo representado en el laboratorio requiere IPP o LPR, se documentará expresamente la adaptación. Las interfaces HTTP/HTTPS de las impresoras permanecerán restringidas a `INFORMATICA_ADMIN`.

## 6. Red de gestión

La VLAN 70 - GESTION estará reservada para las interfaces de administración de la infraestructura.

Se prevé inicialmente el siguiente direccionamiento:

| Dispositivo | Dirección IP |
| --- | --- |
| SW-CPD | 192.168.70.10 |
| SW-PBJ | 192.168.70.11 |
| SW-P1 | 192.168.70.12 |
| SW-P2 | 192.168.70.13 |
| AP-01 | 192.168.70.20 |
| AP-02 | 192.168.70.21 |
| AP-03 | 192.168.70.22 |
| AP-04 | 192.168.70.23 |

El OPNsense utilizará `192.168.70.1` como interfaz/gateway de la VLAN 70 - GESTION, además de las direcciones `.1` correspondientes al resto de VLAN. Su administración desde la red interna quedará limitada a `INFORMATICA_ADMIN`.

El acceso a estos elementos quedará reservado a INFORMATICA_ADMIN mediante los servicios administrativos que resulten necesarios.

## 7. Redes inalámbricas

La red WIFI_CORP podrá acceder a Internet, utilizar DNS en SRV-DC01 y SMB en SRV-FS01 y acceder a los servicios de impresión autorizados. No podrá administrar la infraestructura ni iniciar comunicaciones directas contra los puestos de las VLAN cableadas.

La red WIFI_PUBLICA dispondrá únicamente de los servicios necesarios para el acceso a Internet. No podrá acceder a SRV-DC01, SRV-FS01, impresoras, interfaces de gestión ni al resto de redes internas.

El servicio DHCP se utilizará exclusivamente en WIFI_CORP (`192.168.80.50-192.168.80.200`) y WIFI_PUBLICA (`192.168.90.50-192.168.90.250`).

## 8. Criterio para la implementación

Las reglas descritas en este documento se trasladarán posteriormente a políticas de firewall. Las políticas específicas de permiso se situarán antes de las reglas generales de denegación para garantizar que únicamente se habiliten los flujos expresamente definidos.

La matriz se utilizará también para preparar pruebas positivas y negativas. De esta forma se comprobará no solo que los servicios autorizados funcionan, sino también que los accesos no autorizados permanecen bloqueados.


## 9. Orden lógico de las políticas de OPNsense

La matriz se trasladará al firewall siguiendo un orden de reglas específicas a generales:

1. Permitir `INFORMATICA_ADMIN` hacia la VLAN GESTION mediante HTTPS, SSH e ICMP.
2. Permitir `INFORMATICA_ADMIN` hacia la administración de impresoras mediante HTTP/HTTPS.
3. Permitir la administración necesaria de SRV-DC01 y SRV-FS01 desde `INFORMATICA_ADMIN`.
4. Permitir DNS hacia SRV-DC01 desde las redes corporativas autorizadas.
5. Permitir SMB hacia SRV-FS01 desde las redes corporativas autorizadas.
6. Permitir impresión TCP 9100 hacia la VLAN IMPRESORAS desde las redes corporativas autorizadas.
7. Permitir salida a Internet desde las redes corporativas.
8. Permitir salida a Internet desde WIFI_PUBLICA.
9. Bloquear WIFI_PUBLICA hacia todas las redes internas.
10. Bloquear el acceso no autorizado a GESTION, administración de impresoras y servicios administrativos de servidores.
11. Bloquear el tráfico directo entre las VLAN de usuarios salvo los flujos expresamente autorizados.

Este orden es una referencia de diseño. Durante la implementación se adaptará a la sintaxis y al modelo de evaluación de reglas de OPNsense, conservando el principio de **mínimo privilegio y denegación por defecto**.

## 10. Relación con las pruebas

La matriz permitirá construir pruebas positivas y negativas equivalentes. Entre las comprobaciones mínimas se incluirán:

- acceso DNS y SMB autorizado desde una VLAN corporativa;
- bloqueo de esos servicios desde WIFI_PUBLICA;
- impresión autorizada mediante TCP 9100;
- bloqueo de HTTP/HTTPS de una impresora desde un usuario normal;
- acceso HTTP/HTTPS de una impresora desde PC-IT-01 o PC-IT-02;
- acceso de Informática a VLAN GESTION;
- bloqueo de Urbanismo a VLAN GESTION aun compartiendo VLAN 30 con Informática;
- acceso a Internet desde WIFI_CORP y WIFI_PUBLICA;
- bloqueo de WIFI_PUBLICA hacia cualquier red interna;
- bloqueo de comunicación directa entre dos VLAN de usuarios.

Cada prueba conservará evidencia del resultado observado para compararlo con el comportamiento esperado definido antes de la implementación.
