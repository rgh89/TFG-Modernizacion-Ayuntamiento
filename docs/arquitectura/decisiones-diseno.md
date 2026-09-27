# Decisiones de diseño

Registro de las principales decisiones de ingeniería adoptadas durante el proyecto.

## DD-01 — Una única sede en el alcance
Se limita la implementación a la sede principal para mantener un alcance viable. La interconexión multisede, WAN, VPN site-to-site, redundancia y QoS se consideran ampliaciones futuras.

## DD-02 — Segmentación por plantas y funciones
Se evita crear una VLAN por cada departamento. Los puestos ordinarios se agrupan por planta, manteniendo segmentos específicos cuando existe una necesidad funcional clara: Policía, servidores, impresoras, gestión y Wi-Fi.

## DD-03 — Informática dentro de PLANTA_2
Los equipos de Informática comparten VLAN30 con Urbanismo. Los privilegios administrativos no dependen de una VLAN exclusiva, sino de reglas de firewall aplicadas a equipos de administración identificados.

## DD-04 — Red GESTION independiente
La administración de switches, AP y firewall se separa del tráfico de usuario mediante VLAN70. Solo equipos administrativos autorizados podrán acceder a ella.

## DD-05 — /24 por VLAN
Se emplean redes /24 para facilitar lectura, administración, documentación y reproducción en laboratorio. El objetivo no es optimizar al máximo el espacio IPv4, sino mantener un diseño claro y verificable.

## DD-06 — Firewall como punto de control inter-VLAN
El firewall centraliza el control de comunicaciones entre segmentos. Se adopta un enfoque de denegación inter-VLAN por defecto y autorización explícita de los flujos justificados. La implementación del laboratorio se realizará con OPNsense.

## DD-07 — Reutilización del cableado Cat 6
Se mantiene el cableado estructurado existente. No se incorpora fibra óptica al alcance al no existir una necesidad demostrada que justifique sustituir los enlaces actuales.

## DD-08 — Sustitución de electrónica activa
Se propone renovar switches y puntos de acceso para disponer de gestión, VLAN y capacidades acordes con la arquitectura diseñada, reutilizando infraestructura pasiva y servicios existentes cuando resulta viable.

## DD-09 — DHCP limitado inicialmente a Wi-Fi
Las redes WIFI_CORP y WIFI_INVITADOS utilizarán DHCP. El resto del laboratorio se configura de forma controlada con direccionamiento fijo o predefinido para simplificar las pruebas.

## DD-10 — Sin DMZ en el alcance actual
No se implementa una DMZ al no existir un servicio publicado que la requiera. Puede contemplarse como evolución si aparecen servicios expuestos.

## DD-11 — Sin VPN en el núcleo del TFG
El acceso remoto y las VPN no son necesarios para responder a las preguntas de investigación actuales y se reservan como posible ampliación.

## DD-12 — Simulación lógica de Wi-Fi
El laboratorio valida la separación lógica de WIFI_CORP y WIFI_INVITADOS, pero no reproduce la capa radioeléctrica. No se evaluarán cobertura, interferencias ni roaming.

## DD-13 — AOS-CX como plataforma de laboratorio
El switching físico propuesto se basa en HPE Networking Instant On, mientras que el laboratorio utiliza AOS-CX Switch Simulator para reproducir conceptos de switching gestionable. No se afirma que el simulador emule exactamente el hardware propuesto.

## DD-14 — Implementación incremental
Se comenzará con un único trunk y VLAN10/VLAN50. Tras verificar la base se incorporará progresivamente el resto de segmentos y reglas, reduciendo la dificultad de diagnóstico.

## DD-15 — Sustitución de FortiGate-VM por OPNsense en el laboratorio
Durante la fase inicial se desplegó FortiGate-VM con FortiOS 7.6.7. Las restricciones de la licencia de evaluación disponible condicionaban la reproducción completa de la matriz de comunicaciones, especialmente por el número de políticas permitido. Para evitar adaptar artificialmente los experimentos a una limitación de licencia, se adopta OPNsense Community Edition como firewall del laboratorio.

El cambio no modifica la arquitectura lógica: se mantienen las nueve VLAN, el trunk 802.1Q, el direccionamiento, la política de denegación por defecto, NAT, DHCP para las VLAN 80/90 y el plan de pruebas.

## DD-16 — Firewall alojado en plataforma dedicada
Para la propuesta de implantación se contempla que OPNsense se ejecute en un servidor o appliance x86 dedicado con interfaces de red suficientes para separar WAN y LAN/trunk. El modelo y dimensionamiento definitivo se cerrarán después de comprobar los requisitos de rendimiento y disponibilidad. No se alojará el firewall de producción dentro del mismo host que concentra los servicios corporativos.

## DD-17 — Reserva de capacidades para un futuro TFG de Ciberseguridad
La infraestructura podrá servir como base para incorporar posteriormente herramientas de monitorización, detección, análisis de vulnerabilidades y centralización de eventos. Estas herramientas no forman parte de la implementación ni de la evaluación del presente TFG y se documentarán separadamente para evitar ampliar el alcance actual.
