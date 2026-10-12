# Arquitectura propuesta

## 1. Objetivo

La arquitectura propuesta moderniza la red de una sede municipal de aproximadamente 45 empleados mediante la sustitución de la electrónica activa existente, la segmentación lógica y el control centralizado de las comunicaciones entre segmentos.

El diseño se reproducirá de forma representativa en un laboratorio virtualizado para comprobar que los flujos autorizados funcionan y que los no autorizados permanecen bloqueados.

## 2. Alcance

La actuación se limita a una única sede municipal. Se reutilizan el cableado estructurado Cat 6, los armarios de comunicaciones, el servidor físico y los servicios corporativos existentes.

Se sustituyen los switches actuales y los cuatro puntos de acceso inalámbrico. Se incorpora un firewall OPNsense como gateway de las VLAN y punto central de aplicación de reglas, alojado en un servidor/appliance x86 dedicado.

No forman parte del alcance la migración completa de Active Directory, GPO, copias de seguridad, almacenamiento, interconexión multisede ni una adecuación completa al ENS. El laboratorio sí incorpora WireGuard como servicio representativo de acceso remoto para validar una política de mínimo privilegio.

## 3. Componentes principales

- Firewall OPNsense sobre servidor/appliance x86 dedicado, pendiente de dimensionamiento final.
- Un switch HPE Networking Instant On 1960 JL806A en el CPD.
- Un switch Instant On 1960 JL809A de 48 puertos PoE en planta baja.
- Dos switches Instant On 1960 JL807A de 24 puertos PoE en plantas 1 y 2.
- Cuatro puntos de acceso HPE Networking Instant On AP22.
- Servidor físico existente reutilizado como host de virtualización.
- SRV-DC01, Windows Server, con AD DS y DNS preexistentes.
- SRV-FS01, Linux, con servicio SMB/Samba preexistente.
- Cinco impresoras de red.
- Router/ONT del operador.

## 4. Topología

El CPD se encuentra en la planta segunda. En él se sitúan los equipos de los operadores, el firewall OPNsense sobre plataforma dedicada, SW-CPD y el servidor físico corporativo reutilizado para servicios virtualizados.

Desde SW-CPD parten tres enlaces Ethernet sobre cableado Cat 6 existente hacia SW-PBJ, SW-P1 y SW-P2. Estos enlaces se configuran como trunks IEEE 802.1Q y transportan únicamente las VLAN necesarias en cada planta.

El OPNsense se conecta a SW-CPD mediante un trunk 802.1Q y dispone de una interfaz lógica para cada VLAN. Las direcciones `.1` de cada subred actúan como gateway.

## 5. Segmentación

Se definen diez VLAN:

| VLAN | Nombre | Finalidad |
| ---: | --- | --- |
| 10 | PLANTA_BAJA | Registro, Tributos/Recaudación y atención al ciudadano |
| 20 | PLANTA_1 | Secretaría/Alcaldía, Intervención/Tesorería y RRHH |
| 30 | PLANTA_2 | Urbanismo e Informática |
| 40 | POLICIA | Policía Local |
| 50 | SERVIDORES | Servicios internos |
| 60 | IMPRESORAS | Impresoras de red |
| 70 | GESTION | Administración de infraestructura |
| 80 | WIFI_CORP | Wi-Fi corporativa |
| 90 | WIFI_PUBLICA | Wi-Fi pública/invitados |
| 100 | DMZ | Servicios publicados y aislados de las redes internas |

La VLAN 30 contiene tanto Urbanismo como Informática. Los privilegios administrativos se conceden exclusivamente a PC-IT-01 (`192.168.30.10`) y PC-IT-02 (`192.168.30.11`) mediante el objeto `INFORMATICA_ADMIN` del firewall.

## 6. Servicios corporativos

Los servicios de Active Directory, DNS y archivos ya existen antes de la modernización. En el laboratorio se reproducen mediante:

- SRV-DC01: `192.168.50.10`, AD DS y DNS.
- SRV-FS01: `192.168.50.11`, SMB/Samba.
- SRV-WEB01: `192.168.100.10`, Apache HTTP/HTTPS en DMZ.

Su finalidad dentro del TFG es servir como recursos representativos para comprobar el funcionamiento de la segmentación y de las políticas del firewall. No se evalúa su implantación ni administración detallada.

## 7. Red inalámbrica

Los cuatro AP22 proporcionan dos redes diferenciadas:

- WIFI_CORP, asociada a VLAN 80.
- WIFI_PUBLICA, asociada a VLAN 90.

Las interfaces de gestión de los AP pertenecen a VLAN 70. WIFI_CORP puede acceder a los recursos internos expresamente autorizados; WIFI_INVITADOS dispone únicamente de acceso a Internet y permanece aislada de las redes internas.

El OPNsense proporciona DHCP únicamente a VLAN 80 y VLAN 90. VLAN100 utiliza direccionamiento estático para el servidor web representativo.

## 8. Control de comunicaciones

La política general es de denegación por defecto entre VLAN. El OPNsense permite únicamente los flujos definidos previamente en la matriz de comunicaciones.

Entre los casos principales se encuentran:

- acceso corporativo a DNS y SMB;
- acceso de usuarios a impresión sin acceso a la administración de las impresoras;
- administración de infraestructura e impresoras únicamente desde `INFORMATICA_ADMIN`;
- bloqueo del tráfico directo entre VLAN de usuarios salvo excepciones expresas;
- aislamiento de WIFI_INVITADOS respecto de todas las redes internas;
- salida a Internet de los segmentos autorizados.

## 9. Laboratorio y validación

El laboratorio no reproducirá los 45 puestos completos. Se utilizarán clientes representativos de las VLAN necesarias, junto con OPNsense, switching virtual o equivalente y los dos servidores auxiliares.

La validación se basará en una matriz de comunicaciones definida antes de las pruebas. Para cada caso se registrarán origen, destino, comportamiento esperado, resultado observado, cumplimiento y evidencia.

La arquitectura se considerará correctamente implementada cuando los flujos definidos como permitidos funcionen y los definidos como restringidos permanezcan bloqueados en las pruebas realizadas.


## 10. Evolución futura de ciberseguridad

La arquitectura deja preparada una base sobre la que, en un proyecto posterior de Ciberseguridad, podrán incorporarse herramientas específicas de monitorización, detección, análisis de vulnerabilidades y centralización de eventos. Esa ampliación se mantiene expresamente fuera del alcance de este TFG. Las futuras reglas o integraciones de seguridad se diseñarán sobre OPNsense sin alterar los objetivos actuales de segmentación y validación.


## 11. Acceso remoto y continuidad WAN

El laboratorio incorpora WireGuard con red de túnel 10.10.100.0/24 para validar acceso remoto de mínimo privilegio. El cliente representativo puede alcanzar el servicio SMB autorizado de SRV-FS01, mientras se mantienen bloqueados los accesos probados a recursos internos no autorizados.

También se implementa una segunda WAN de laboratorio. OPNsense utiliza un grupo de gateways con WAN principal en Tier 1 y WAN_BACKUP en Tier 2. Esta ampliación permite comprobar failover y failback sin modificar el objetivo central de segmentación.
