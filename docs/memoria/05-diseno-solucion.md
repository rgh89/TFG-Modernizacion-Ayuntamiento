# 5. Diseño del escenario y de la solución experimental

## 5.1 Escenario municipal

El escenario representa un ayuntamiento ficticio de aproximadamente 45 empleados distribuido en una sede principal y una dependencia de Policía Local. Se parte de una infraestructura funcional pero con segmentación lógica insuficiente. Se conservan elementos aprovechables, como el cableado Cat6, armarios de comunicaciones y capacidad de servidor existente, mientras la modernización se centra en electrónica de red, segmentación y control de comunicaciones.

## 5.2 Arquitectura propuesta

La solución sitúa OPNsense como gateway y punto de control inter-VLAN. Un switch principal, SW-CPD, concentra el trunk hacia OPNsense, los enlaces a servidores y los trunks hacia SW-PBJ, SW-P1 y SW-P2.

Los servidores se conectan directamente a SW-CPD. Por este motivo, VLAN50 SERVIDORES no necesita transportarse hacia los switches de planta.

## 5.3 Segmentación y direccionamiento

| VLAN | Nombre | Red | Gateway |
|---:|---|---|---|
| 10 | PLANTA_BAJA | 192.168.10.0/24 | 192.168.10.1 |
| 20 | PLANTA_1 | 192.168.20.0/24 | 192.168.20.1 |
| 30 | PLANTA_2 | 192.168.30.0/24 | 192.168.30.1 |
| 40 | POLICIA | 192.168.40.0/24 | 192.168.40.1 |
| 50 | SERVIDORES | 192.168.50.0/24 | 192.168.50.1 |
| 60 | IMPRESORAS | 192.168.60.0/24 | 192.168.60.1 |
| 70 | GESTION | 192.168.70.0/24 | 192.168.70.1 |
| 80 | WIFI_CORP | 192.168.80.0/24 | 192.168.80.1 |
| 90 | WIFI_PUBLICA | 192.168.90.0/24 | 192.168.90.1 |
| 100 | DMZ | 192.168.100.0/24 | 192.168.100.1 |

Se utiliza una máscara /24 de forma uniforme en todas las VLAN. Esta decisión no responde a una necesidad de 254 hosts por segmento, sino a un criterio de simplicidad, legibilidad y reproducibilidad del laboratorio. En un despliegue de producción el dimensionamiento debería revisarse según el número real de equipos y podrían emplearse subredes VLSM más ajustadas, por ejemplo /27 o /28 en segmentos reducidos.

La VLAN realiza la separación lógica en capa 2. La comunicación entre redes requiere encaminamiento de capa 3, realizado por OPNsense, donde además se aplica la política de filtrado.

## 5.4 Enlaces troncales

El trunk OPNsense-SW-CPD transporta las VLAN funcionales del escenario, incluida VLAN100 DMZ. Los enlaces hacia plantas se limitan a los segmentos necesarios:

| Enlace | VLAN previstas |
|---|---|
| SW-CPD → SW-PBJ | 10, 40, 60, 70, 80, 90 |
| SW-CPD → SW-P1 | 20, 60, 70, 80, 90 |
| SW-CPD → SW-P2 | 30, 60, 70, 80, 90 |

## 5.5 Servicios representativos

SRV-DC01, con dirección 192.168.50.10, representa Active Directory y DNS del dominio `aytoriesgosa.local`. SRV-FS01, con dirección 192.168.50.11, representa el almacenamiento compartido mediante Debian y Samba integrado con el dominio. SRV-WEB01, con dirección 192.168.100.10 en VLAN100 DMZ, representa un servicio web separado de las redes internas y ofrece HTTP/HTTPS para las pruebas de publicación controlada.

## 5.6 Redes inalámbricas

La red corporativa se asigna a VLAN80 y la red pública a VLAN90. Ambas dispondrán de DHCP, pero su política será diferente: WIFI_CORP podrá acceder únicamente a los servicios internos previstos y a Internet, mientras WIFI_PUBLICA deberá proporcionar acceso externo sin alcanzar recursos internos restringidos.

## 5.7 Política de comunicaciones

La política final se basará en **denegación por defecto entre segmentos y autorización explícita de los flujos necesarios**. La matriz de comunicaciones será la referencia para traducir requisitos a reglas de firewall y posteriormente a casos de prueba.

Durante la construcción del laboratorio pueden existir reglas temporales de diagnóstico. Estas no se considerarán parte de la solución evaluada y deberán retirarse o identificarse antes de P01-P19.

## 5.8 Redundancia de acceso a Internet

Se incorporó una segunda WAN de respaldo en OPNsense para estudiar la continuidad básica del acceso a Internet ante la caída del enlace principal. El grupo `WAN_FAILOVER` prioriza WAN1 y utiliza WAN_BACKUP cuando el enlace principal deja de estar disponible. La continuidad y el retorno automático al enlace prioritario se validaron experimentalmente y se desarrollan en el capítulo de resultados.

Como alternativa de diseño se ha considerado un esquema Multi-WAN activo/activo mediante *policy-based routing* (PBR), en el que ambos operadores permanecen en servicio y determinados flujos pueden utilizar una WAN preferente mientras el tráfico general utiliza la otra, conservando capacidad de contingencia cruzada. Esta alternativa puede facilitar la separación operativa y el diagnóstico de determinados servicios, pero exige justificar las políticas de encaminamiento y aumenta la complejidad de estados, NAT y retorno del tráfico. Por ello, la configuración final de referencia mantiene WAN1 como Tier 1 y WAN_BACKUP como Tier 2. El PBR activo/activo se conserva como ampliación experimental opcional, no como requisito de H1-H3.

## 5.9 Acceso remoto

La solución incorpora WireGuard para representar acceso remoto controlado. El cliente remoto utiliza la red de túnel `10.10.100.0/24` y la política aplica mínimo privilegio: se permite el servicio SMB previsto hacia SRV-FS01 y se bloquean los accesos probados hacia otros recursos internos no autorizados. La validación funcional se recoge en el capítulo 7.

Como alternativa para acceso remoto de usuarios se ha planteado OpenVPN, especialmente en escenarios donde interese integrar autenticación de usuario, certificados o servicios AAA y disponer de una gestión de altas/bajas y auditoría más orientada a identidades. Esta observación no invalida WireGuard: los peers permiten identificar dispositivos, observar el último *handshake* y contadores de tráfico, y el protocolo es válido tanto para túneles permanentes como para acceso remoto. Antes de decidir un cambio se compararán los requisitos reales de identidad, trazabilidad, revocación y simplicidad. Hasta entonces WireGuard permanece como solución implementada y validada.


## 5.10 Decisiones de laboratorio y limitaciones de disponibilidad

El HTTPS de SRV-WEB01 utiliza un certificado autofirmado. Es suficiente para demostrar cifrado y conectividad HTTPS dentro del banco experimental, aunque genera la advertencia de confianza esperada en los clientes. No se desplegará una PKI únicamente para eliminar dicha advertencia, porque la gestión de certificados no forma parte de las preguntas de investigación actuales. En un entorno de producción se utilizaría una CA corporativa o un certificado emitido por una autoridad de confianza.

La redundancia implementada se limita al acceso a Internet mediante dos WAN. No constituye alta disponibilidad integral: OPNsense y SW-CPD continúan siendo puntos únicos de fallo (SPOF). En producción deberían estudiarse mecanismos de redundancia de firewall/gateway, electrónica central y enlaces —por ejemplo, un diseño activo/pasivo y agregación o redundancia de enlaces cuando proceda—. No se incorporan al laboratorio actual porque ampliarían el alcance sin ser necesarios para contrastar H1-H3.


## 5.11 Alcance de servicios y representatividad del laboratorio

La infraestructura de servidores se ha dimensionado para validar la modernización de red, no para reproducir todo el catálogo de sistemas de un Ayuntamiento real. DC01 representa identidad y DNS; FS01 representa almacenamiento integrado con el dominio; el servicio de impresión permite validar VLAN60; y WEB01 existe como servicio experimental para demostrar el comportamiento de la DMZ.

En una implantación real sería habitual separar más roles y podrían existir controladores de dominio redundantes, servidores de aplicaciones, bases de datos, plataformas de virtualización y sistemas específicos de copia de seguridad. Su ausencia en el banco experimental no implica que se desaconsejen: se excluyen porque no son necesarios para responder las preguntas de investigación de este TFG y aumentarían el consumo de recursos y el alcance.

SRV-WEB01 tampoco pretende establecer que el alojamiento local de una web pública sea la arquitectura recomendada para cualquier Ayuntamiento. Su función en el experimento es proporcionar un servicio controlado en VLAN100 sobre el que validar publicación HTTP/HTTPS y aislamiento DMZ. En producción podría optarse por alojamiento externo o cloud tras valorar requisitos, riesgos, disponibilidad y responsabilidades.
