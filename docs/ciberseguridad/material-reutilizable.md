# Material reutilizable para el futuro TFG de Ciberseguridad

## Finalidad

Este documento recoge, de forma progresiva, decisiones, configuraciones, incidencias y evidencias del TFG de Ingeniería Informática que pueden reutilizarse posteriormente como punto de partida para un TFG específico de Ciberseguridad.

El objetivo es evitar reconstruir el escenario desde cero. El TFG actual sigue centrado en diseño, implementación y validación de la infraestructura; el futuro trabajo de Ciberseguridad podrá analizar formalmente sus activos, amenazas, riesgos, medidas de protección, continuidad y adecuación al ENS/MAGERIT.

## 1. Escenario y activos ya identificados

El escenario municipal ya proporciona activos susceptibles de inventario y clasificación:
- firewall OPNsense;
- switches gestionados SW-CPD, SW-PBJ, SW-P1 y SW-P2;
- puntos de acceso;
- servidor de dominio/DNS SRV-DC01;
- servidor de ficheros SRV-FS01;
- impresoras de red;
- puestos de usuario;
- puestos de Informática;
- equipos de Policía Local;
- infraestructura de gestión;
- conectividad a Internet;
- red Wi-Fi corporativa;
- red Wi-Fi pública;
- cableado, racks y alimentación/SAI.

En el futuro TFG se podrá ampliar este inventario con valoración de activos, dependencias y servicios esenciales.

## 2. Segmentación como medida de seguridad

La arquitectura definida separa funciones mediante diez VLAN:
- VLAN10 PLANTA_BAJA;
- VLAN20 PLANTA_1;
- VLAN30 PLANTA_2;
- VLAN40 POLICIA;
- VLAN50 SERVIDORES;
- VLAN60 IMPRESORAS;
- VLAN70 GESTION;
- VLAN80 WIFI_CORP;
- VLAN90 WIFI_PUBLICA;
- VLAN100 DMZ.

Esta separación proporciona material para estudiar:
- reducción de movimientos laterales;
- separación de zonas con diferentes niveles de confianza;
- protección de servidores;
- aislamiento de dispositivos de infraestructura;
- separación específica de Policía Local;
- aislamiento de usuarios públicos respecto de recursos municipales.

## 3. Política de mínimo privilegio y default-deny

El diseño utiliza una política de denegación por defecto entre VLAN y habilita únicamente flujos justificados.

Ejemplos:
- usuarios corporativos → DNS corporativo: permitido;
- usuarios autorizados → SMB: permitido;
- redes autorizadas → impresión: permitido;
- WIFI_PUBLICA → redes municipales: bloqueado;
- usuarios ordinarios → GESTION: bloqueado;
- equipos autorizados de Informática → GESTION: permitido.

Esto podrá reutilizarse posteriormente como evidencia de aplicación de mínimo privilegio, control de comunicaciones y reducción de superficie de exposición.

## 4. Protección de la administración

La VLAN70 GESTION separa la administración de switches, AP y firewall del tráfico ordinario.

Se ha previsto que únicamente equipos concretos de Informática puedan acceder a ella mediante los protocolos administrativos necesarios.

Aspectos reutilizables:
- segregación de administración;
- restricción por origen;
- reducción de exposición de interfaces administrativas;
- pruebas positivas y negativas de acceso;
- registro de intentos permitidos/bloqueados.

## 5. Wi-Fi pública y corporativa

La separación entre VLAN80 WIFI_CORP y VLAN90 WIFI_PUBLICA permite analizar dos niveles de confianza diferentes.

WIFI_CORP dispone únicamente de accesos corporativos justificados y salida a Internet.

WIFI_PUBLICA debe disponer de Internet sin acceso a servidores, impresoras, gestión ni redes internas municipales.

Esta configuración proporciona casos claros para análisis de amenazas, aislamiento de invitados y validación de controles.

## 6. Autenticación y autorización: AD + Samba

Se plantea integrar SRV-FS01 Linux/Samba con Active Directory.

La idea es utilizar grupos de seguridad departamentales, por ejemplo:
- GG_URBANISMO;
- GG_POLICIA;
- GG_INTERVENCION;
- GG_INFORMATICA.

Las carpetas compartidas podrán autorizarse por grupo. De esta forma existirán dos controles complementarios:
1. OPNsense determina desde qué redes puede alcanzarse el servicio SMB.
2. Active Directory + Samba determinan qué usuario/grupo puede acceder a cada recurso.

Esto permite generar evidencias de:
- autenticación centralizada;
- autorización basada en grupos;
- mínimo privilegio;
- segregación por departamento;
- acceso autorizado;
- acceso denegado;
- diferencia entre control de red y control de acceso a la información.

No es necesario reproducir todos los empleados: bastará una muestra representativa con usuarios, grupos y recursos ficticios.

## 7. Incidencias técnicas aprovechables como casos de seguridad

Durante el laboratorio ya se han producido incidencias útiles:

### Mapeo de interfaces VMware/AOS-CX
Se comprobó que asumir el mapeo de interfaces podía conducir a una configuración incorrecta. Fue necesario validar empíricamente el recorrido mediante aprendizaje MAC y otras pruebas.

### Puerto 1/1/3 con configuración efectiva incorrecta
Aunque visualmente se esperaba un puerto access para VLAN80, la configuración efectiva conservaba parámetros de trunk. El tráfico del cliente terminó asociado a una VLAN incorrecta hasta comprobar la configuración real mediante CLI.

Este caso puede utilizarse para estudiar:
- errores de configuración;
- validación de cambios;
- riesgo de confiar únicamente en la representación gráfica;
- necesidad de comprobaciones posteriores a la implantación;
- importancia de configuración segura y revisión técnica.

### VLAN29 temporal
La VLAN29 y su SVI se utilizaron durante fases anteriores del laboratorio y posteriormente se eliminaron al dejar de ser necesarias.

Es un ejemplo útil del principio de retirar configuraciones temporales y reducir elementos innecesarios antes de pasar a producción.

## 8. Evidencias ya previstas

Durante el TFG de Informática se recogerán:
- topología;
- configuraciones relevantes;
- VLAN y trunks;
- reglas de OPNsense;
- tablas MAC/ARP cuando sean relevantes;
- pruebas de tráfico permitido;
- pruebas de tráfico bloqueado;
- logs;
- resultados de P01–P19;
- incidencias y resolución;
- configuración final frente a configuraciones temporales.

Estas evidencias podrán reutilizarse en Ciberseguridad sin presentar el laboratorio como una auditoría formal que todavía no se ha realizado.

## 9. Gestión del cambio y continuidad

El plan de implantación real incorpora:
- preconfiguración;
- copias de configuraciones;
- migración por bloques;
- ventanas de mantenimiento;
- pruebas después de cada fase;
- criterios de aceptación;
- rollback;
- estabilización;
- documentación final.

Para Ciberseguridad esto proporciona una base para estudiar posteriormente:
- continuidad de negocio;
- recuperación;
- disponibilidad;
- procedimientos ante fallos;
- dependencias críticas;
- DRP y medidas organizativas/técnicas.

## 10. Líneas para MAGERIT y ENS

En el futuro trabajo se podrá partir del escenario construido para realizar, entre otras tareas:
- inventario y clasificación de activos;
- identificación de amenazas;
- análisis de dependencias;
- valoración de impacto;
- análisis y tratamiento de riesgos mediante MAGERIT;
- selección y justificación de salvaguardas;
- estudio de medidas del ENS aplicables;
- declaración de aplicabilidad, si procede dentro del alcance académico;
- continuidad;
- monitorización;
- gestión de incidentes.

Estas actividades NO se consideran realizadas por el hecho de disponer de segmentación o firewall. Requerirán su propio análisis formal en el futuro TFG.

## 11. Material pendiente de incorporar progresivamente

A medida que avance el laboratorio se añadirán:
- pruebas finales de WIFI_CORP y WIFI_PUBLICA;
- reglas definitivas de cada VLAN;
- aislamiento de Policía;
- acceso administrativo desde Informática;
- permisos reales de prueba AD/Samba;
- logs representativos;
- pruebas negativas;
- configuración final tras eliminar reglas TEMP;
- incidencias relevantes;
- resultados P01–P19;
- decisiones de endurecimiento que se adopten.

## 12. Separación entre ambos TFG

**TFG Ingeniería Informática:** diseña, implementa y valida la modernización y segmentación de la infraestructura.

**TFG Ciberseguridad:** podrá tomar esa infraestructura como escenario ya definido y estudiar de forma específica riesgos, amenazas, ENS, MAGERIT, controles de seguridad, continuidad, monitorización e incidentes.

Esta separación permite reutilizar el trabajo técnico sin duplicar el objetivo académico de ambos proyectos.


## 13. Evolución técnica reservada para el TFG de Ciberseguridad

Para evitar que el TFG de Ingeniería Informática absorba el alcance específico de Ciberseguridad, la infraestructura actual se dejará correctamente segmentada y con controles básicos de seguridad, pero se reservará para el futuro TFG una fase de análisis y endurecimiento más profunda.

El punto de partida será una copia o snapshot del laboratorio final de Ingeniería Informática. Esto permitirá comparar de forma reproducible un estado inicial, el análisis de riesgos, la aplicación de nuevos controles y el estado final securizado.

### Servicios adicionales candidatos

Se plantea ampliar el escenario de Ciberseguridad con servicios municipales ficticios que aporten activos expuestos y riesgos reales que analizar:

- servidor web municipal ubicado en una DMZ;
- publicación HTTPS y gestión de certificados/TLS;
- servidor de correo como ampliación opcional, únicamente si el alcance final lo justifica;
- separación y control de comunicaciones entre WAN, DMZ y redes internas.

La opción prioritaria será el servidor web en DMZ. El servidor de correo se considera opcional para evitar un crecimiento innecesario del alcance.

### Controles y herramientas reservados para Ciberseguridad

Como posibles elementos de implementación y validación se estudiarán:

- Wazuh para centralización de eventos, correlación y alertas;
- IDS/IPS, previsiblemente Suricata sobre OPNsense;
- escaneo controlado de vulnerabilidades;
- hardening de Windows Server, Debian, OPNsense y dispositivos de red;
- revisión de privilegios y cuentas administrativas;
- políticas avanzadas de Active Directory/GPO;
- registro y centralización de logs;
- detección y respuesta ante incidentes;
- pruebas controladas antes y después de aplicar medidas;
- continuidad y recuperación desde la perspectiva de seguridad.

La selección definitiva dependerá del alcance académico aprobado y no implica que todas estas tecnologías deban implantarse.

## 14. NetBox como puente entre Informática y Ciberseguridad

NetBox no se implantará en el TFG de Ingeniería Informática. Se reserva para Ciberseguridad como posible herramienta de inventario técnico/IPAM, siempre que contribuya al inventario formal de activos y a la trazabilidad del análisis de riesgos.

En el futuro TFG de Ciberseguridad este inventario podrá reutilizarse como base para:

- inventario formal de activos;
- clasificación y valoración de activos;
- identificación de dependencias;
- asociación de amenazas y riesgos;
- preparación del análisis MAGERIT;
- estudio de medidas ENS.

Si se implanta en Ciberseguridad, NetBox documentará infraestructura y direccionamiento, pero no sustituirá MAGERIT ni la valoración formal de activos y riesgos.

## 15. Criterio de seguridad del TFG de Informática

No se dejarán vulnerabilidades deliberadas para generar contenido para el futuro TFG. La infraestructura de Informática deberá terminar con una configuración básica de seguridad técnicamente correcta.

Entre los controles que sí corresponden al TFG actual están:

- segmentación mediante VLAN;
- política default-deny entre redes;
- apertura únicamente de servicios justificados;
- aislamiento de WIFI_PUBLICA;
- protección de la VLAN de GESTION;
- administración restringida desde equipos autorizados de Informática;
- acceso a AD/DNS, Samba e impresión únicamente según necesidad;
- eliminación de reglas temporales antes de las pruebas finales.

El TFG de Ciberseguridad profundizará posteriormente en evaluación formal, endurecimiento, detección, monitorización de seguridad, respuesta a incidentes y continuidad, en lugar de depender de una red artificialmente insegura.

## 16. Posible secuencia del futuro TFG de Ciberseguridad

Una secuencia de trabajo candidata será:

1. importar y revisar el escenario final del TFG de Informática;
2. inventariar y clasificar activos, implantando NetBox si queda justificado;
3. realizar el análisis MAGERIT y estudiar el ENS aplicable;
4. identificar riesgos, vulnerabilidades y medidas prioritarias;
5. auditar y securizar la DMZ y el servicio web heredados;
6. aplicar hardening y controles adicionales;
7. incorporar IDS/IPS y centralización de eventos con Wazuh;
8. ejecutar pruebas controladas de detección, bloqueo y acceso;
9. comparar el estado previo y posterior a las medidas;
10. elaborar el plan de tratamiento, continuidad y conclusiones.

Esta planificación es una reserva de trabajo y una línea de continuidad. No constituye todavía el diseño definitivo del futuro TFG de Ciberseguridad.


## 17. Nuevos elementos heredables: DMZ, VPN y doble WAN

El TFG de Informática ha ampliado el escenario con elementos que deberán conservarse como línea base para Ciberseguridad:

- VLAN100 DMZ (`192.168.100.0/24`);
- SRV-WEB01 Debian (`192.168.100.10`) con Apache y OpenSSH;
- aislamiento DMZ respecto de redes internas;
- WireGuard en OPNsense (`wg0`, `10.10.100.1/24`, UDP/51820);
- cliente representativo `PC-VPN-01` (`10.10.100.2/32`);
- política VPN de mínimo privilegio: Internet y SMB a SRV-FS01, sin acceso general a VLAN internas;
- doble WAN con grupo `WAN_FAILOVER`;
- WAN principal y WAN_BACKUP sobre enlaces virtuales/físicos diferenciados;
- validación de failover y failback mediante cambio de IP pública.

Estos componentes permiten estudiar posteriormente superficie de exposición, acceso remoto, segmentación por zonas, continuidad y monitorización de eventos sin reconstruir el escenario.

## 18. Herramientas previstas para el futuro TFG de Ciberseguridad

Inventario inicial, sujeto a justificación académica y evitando solapamientos:

- **OPNsense + Suricata**: firewall e IDS/IPS;
- **Wazuh**: SIEM/XDR, agentes, centralización y correlación de eventos;
- **Greenbone/OpenVAS**: análisis controlado de vulnerabilidades;
- **Nmap**: descubrimiento, inventario técnico y comprobación de exposición;
- **Wireshark**: captura y análisis de tráfico; también se utilizará de forma selectiva en el TFG de Informática para validación;
- **Lynis**: auditoría y hardening de sistemas Linux;
- **Microsoft Security Compliance Toolkit / Policy Analyzer**: revisión de configuración y hardening de Windows cuando proceda;
- **NetBox**: inventario de activos, direccionamiento, VLAN, interfaces y dependencias.

La parte metodológica prevista incluye MAGERIT, ENS, análisis y tratamiento de riesgos, declaración de aplicabilidad cuando proceda, continuidad/DRP y gestión de incidentes. La presencia de una herramienta en esta lista no implica que deba instalarse si no aporta una evidencia o control concreto al alcance final.
