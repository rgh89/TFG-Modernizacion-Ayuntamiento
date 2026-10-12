# Hoja de ruta — futuro TFG de Ingeniería en Ciberseguridad

> Documento de planificación. No forma parte todavía del alcance ejecutado del TFG de Ingeniería Informática. Se prepara para poder iniciar el futuro TFG de Ciberseguridad a partir de enero de 2027 sin reconstruir el escenario.

## 1. Idea de partida

Utilizar como escenario base la infraestructura municipal construida y validada en el TFG de Ingeniería Informática. El nuevo trabajo no consistirá en volver a diseñar la LAN, sino en realizar una evaluación de seguridad formal, identificar riesgos y aplicar/validar controles adicionales.

Título de trabajo provisional:

**Análisis de riesgos, adecuación y securización de una infraestructura tecnológica municipal**

La denominación definitiva dependerá de la línea y requisitos que apruebe el tutor.

## 2. Objetivo general

Evaluar y mejorar la seguridad de una infraestructura municipal ficticia pero técnicamente reproducible mediante inventario y clasificación de activos, análisis de riesgos, estudio del ENS, hardening, segmentación de zonas expuestas, monitorización y pruebas controladas de los controles implantados.

## 3. Punto de partida heredado de Informática

El escenario base deberá conservar:
- OPNsense;
- SW-CPD, SW-PBJ, SW-P1 y SW-P2;
- VLAN 10/20/30/40/50/60/70/80/90/100;
- SRV-DC01 con AD DS y DNS;
- SRV-FS01 con Debian/Samba integrado con el dominio;
- clientes Windows representativos;
- Wi-Fi corporativa y pública;
- impresoras representativas;
- estación administrativa PC-IT;
- política básica default-deny y permisos justificados;
- evidencias P01-P19 y configuraciones finales.

Antes de iniciar Ciberseguridad se realizará snapshot/copia del estado final para disponer de una línea base reproducible.

## 4. Qué NO repetir

No volver a dedicar el TFG a explicar desde cero:
- creación de VLAN;
- funcionamiento básico de trunks;
- instalación básica de AD/DNS;
- instalación básica de Samba;
- direccionamiento IP;
- montaje físico/lógico elemental de la LAN.

Estos elementos se describirán como infraestructura heredada y se citarán como punto de partida.

## 5. Fases propuestas

### Fase 0 — Preparación y línea base
1. Recuperar snapshot final del laboratorio de Informática.
2. Verificar que las pruebas funcionales básicas siguen pasando.
3. Exportar configuraciones y documentación.
4. Crear o revisar el inventario técnico; NetBox podrá implantarse aquí si aporta valor como IPAM/DCIM.
5. Crear una línea base de seguridad antes de aplicar nuevos controles.

### Fase 1 — Inventario y clasificación de activos
Partir del inventario técnico para identificar activos:
- información;
- servicios;
- aplicaciones;
- equipos;
- comunicaciones;
- instalaciones;
- personas/roles.

Documentar dependencias entre servicios. NetBox será fuente técnica de inventario, pero la valoración de seguridad se realizará específicamente en este TFG.

### Fase 2 — MAGERIT
Realizar el análisis formal:
1. identificación de activos;
2. dependencias;
3. dimensiones de seguridad;
4. valoración;
5. amenazas aplicables;
6. degradación/probabilidad según metodología utilizada;
7. riesgo;
8. salvaguardas existentes;
9. riesgo residual;
10. plan de tratamiento.

No inventar valores sin justificar criterios y escalas.

### Fase 3 — ENS
Determinar el alcance académico del estudio ENS y:
- identificar servicios/sistemas afectados;
- categorizar el sistema cuando proceda;
- estudiar las medidas aplicables;
- analizar el estado inicial;
- preparar una matriz de adecuación;
- justificar medidas implantadas, pendientes y no aplicables;
- elaborar una declaración de aplicabilidad si el alcance docente lo permite.

El TFG no afirmará una certificación o conformidad oficial que no se haya obtenido.

### Fase 4 — Evaluación y securización de la DMZ heredada
Partir de la VLAN100 DMZ ya creada en Informática y evaluar su exposición, reglas, hardening y monitorización.

Servicio prioritario:
- servidor web municipal ficticio.

Objetivos:
- publicar únicamente los puertos necesarios;
- impedir acceso indiscriminado DMZ → LAN;
- administración desde origen autorizado;
- HTTPS/TLS;
- registro de accesos;
- hardening del sistema y servicio;
- pruebas WAN/DMZ/LAN.

El servidor de correo queda como ampliación opcional. Solo se incorporará si el alcance final necesita más superficie de estudio.

### Fase 5 — Hardening
Crear una línea base y aplicar medidas a:
- Windows Server / Active Directory;
- Debian/Samba;
- OPNsense;
- switches;
- cuentas administrativas;
- servicio web/DMZ.

Ejemplos de áreas a estudiar:
- servicios innecesarios;
- actualizaciones;
- contraseñas y privilegios;
- acceso remoto;
- protocolos inseguros;
- configuración de firewall;
- permisos;
- auditoría;
- bloqueo de administración desde redes no autorizadas.

### Fase 6 — Gestión de vulnerabilidades
Realizar análisis controlados únicamente sobre el laboratorio.

Flujo:
1. descubrimiento/inventario;
2. escaneo inicial;
3. clasificación de hallazgos;
4. eliminar falsos positivos;
5. priorizar por riesgo y contexto;
6. aplicar correcciones seleccionadas;
7. repetir escaneo;
8. comparar antes/después.

La herramienta concreta se elegirá en el momento del TFG según mantenimiento, compatibilidad y requisitos académicos.

### Fase 7 — IDS/IPS
Evaluar Suricata sobre OPNsense u otra integración técnicamente adecuada.

Pruebas candidatas:
- tráfico normal;
- escaneo controlado;
- conexiones a servicios no permitidos;
- patrones detectables seleccionados.

Separar claramente:
- tráfico bloqueado por firewall;
- evento detectado por IDS;
- evento bloqueado por IPS.

### Fase 8 — SIEM / monitorización de seguridad
Wazuh es candidato prioritario para centralizar eventos del laboratorio.

Fuentes candidatas:
- SRV-DC01;
- SRV-FS01;
- servidor web;
- OPNsense cuando la integración sea adecuada.

Objetivos:
- centralizar logs;
- generar eventos reproducibles;
- construir casos de uso;
- registrar alertas;
- documentar respuesta.

No instalar Wazuh simplemente para mostrar un dashboard: cada fuente y alerta deberá responder a una pregunta de seguridad.

### Fase 9 — Pruebas de seguridad
Diseñar una batería propia del TFG de Ciberseguridad. Ejemplos:
- usuario no autorizado → recurso departamental: DENEGADO;
- Wi-Fi pública → servidor interno: DENEGADO;
- equipo normal → VLAN GESTION: DENEGADO;
- PC-IT autorizado → administración: PERMITIDO;
- Internet → servicio web publicado: PERMITIDO solo por servicio previsto;
- DMZ → AD/Samba: DENEGADO salvo excepción expresamente justificada;
- escaneo controlado → alerta IDS/SIEM: DETECTADO;
- intento de autenticación seleccionado → evento centralizado;
- vulnerabilidad corregida → no reproducible tras remediación.

Cada prueba deberá conservar evidencia y relacionarse con riesgo/control.

### Fase 10 — Continuidad y recuperación
Aprovechar el escenario para estudiar:
- servicios críticos;
- dependencias;
- RTO/RPO cuando proceda;
- copias de seguridad;
- restauración;
- fallo de componentes;
- procedimientos;
- DRP.

No confundir disponer de backup con tener validada la recuperación.

### Fase 11 — Comparativa final
Comparar:
**línea base → riesgo identificado → medida → prueba → resultado → riesgo residual**.

Esta relación será uno de los ejes del trabajo.

## 6. Herramientas candidatas

Las herramientas se confirmarán al iniciar el TFG y no se consideran comprometidas de antemano:
- OPNsense;
- Suricata;
- Wazuh;
- NetBox;
- herramienta de análisis de vulnerabilidades mantenida en ese momento;
- Windows Event Viewer/PowerShell;
- herramientas Linux de logs y auditoría;
- Wireshark/tcpdump;
- herramientas de prueba de red autorizadas dentro del laboratorio.

## 7. Evidencias que conviene conservar desde Informática

Guardar progresivamente:
- diagramas;
- direccionamiento;
- inventario;
- reglas OPNsense finales;
- exports/configuraciones;
- capturas de VLAN/trunks;
- usuarios/grupos de prueba;
- permisos Samba;
- logs;
- pruebas positivas y negativas;
- incidencias;
- versiones de software;
- snapshots;
- resultados P01-P19.

No almacenar contraseñas, secretos ni datos personales reales en Git.

## 8. Posibles preguntas de investigación

Borradores, pendientes de adaptar al formato exigido por la universidad:
- ¿En qué medida un proceso sistemático de análisis de riesgos y aplicación de controles reduce la exposición de una infraestructura municipal segmentada?
- ¿Qué diferencias medibles existen entre la línea base y el estado posterior al hardening, monitorización y tratamiento de riesgos?
- ¿Cómo contribuyen la segmentación, la gestión de privilegios y la monitorización centralizada a limitar y detectar accesos no autorizados en el escenario estudiado?

No fijar la pregunta definitiva hasta conocer la línea oficial y criterios del tutor.

## 9. Criterio de alcance

Prioridad:
1. MAGERIT/ENS;
2. DMZ + web;
3. hardening;
4. vulnerabilidades;
5. IDS/IPS;
6. Wazuh;
7. pruebas y riesgo residual;
8. continuidad.

Servidor de correo, herramientas adicionales o escenarios ofensivos complejos son opcionales. Si comprometen profundidad, reproducibilidad o calendario, se excluyen.

## 10. Primeros pasos cuando comience el TFG

1. Revisar requisitos oficiales y propuesta del tutor.
2. Congelar una copia del laboratorio de Informática.
3. Actualizar versiones y comprobar compatibilidad.
4. Confirmar alcance y pregunta de investigación.
5. Crear inventario/valoración inicial.
6. Ejecutar línea base y guardar evidencias antes de securizar.
7. Iniciar MAGERIT/ENS.
8. Solo después comenzar las ampliaciones técnicas.

## 11. Principio de trabajo

No convertir el TFG en una colección de herramientas. Cada tecnología debe justificar:
- qué riesgo aborda;
- qué control implementa;
- cómo se valida;
- qué evidencia produce;
- qué mejora medible aporta.

El objetivo es demostrar un proceso de seguridad coherente y reproducible, no el número de programas instalados.

## 12. NetBox en Ciberseguridad

NetBox se reserva para este TFG, no para el de Informática. Su función será centralizar inventario técnico, prefijos, VLAN, interfaces y relaciones entre activos. La información de NetBox podrá alimentar el inventario previo a MAGERIT, pero NetBox no sustituirá la valoración de activos, amenazas, riesgos ni medidas ENS.

## 13. Diferencia académica respecto a Informática

Informática demuestra que la infraestructura segmentada funciona. Ciberseguridad partirá de esa línea base y estudiará riesgo, exposición, hardening, detección, monitorización, vulnerabilidades y resiliencia. DMZ, VPN y doble WAN se consideran activos/controles heredados y no deberán presentarse como nuevas implantaciones salvo cambios de seguridad medibles.


## 14. Elementos deliberadamente reservados desde Informática

Durante la revisión externa del TFG de Informática se identificaron ampliaciones técnicamente válidas que no deben incorporarse solo para hacer más grande aquel trabajo. Se reservan como posibles objetos de estudio de Ciberseguridad:

- pentesting de red controlado y con alcance definido;
- descubrimiento y enumeración de servicios como línea base;
- análisis de vulnerabilidades y comparación antes/después de la remediación;
- MAGERIT y análisis formal de riesgos;
- estudio y matriz de medidas ENS;
- hardening sistemático de OPNsense, Windows Server, Debian/Samba, Apache y electrónica de red;
- PKI/ciclo de vida de certificados si resulta relevante para el riesgo estudiado;
- evaluación de TLS del servicio web;
- IDS/IPS y validación de detección;
- SIEM/Wazuh y correlación de eventos;
- revisión específica de la VPN desde la perspectiva de seguridad;
- pruebas de exposición DMZ desde diferentes zonas;
- evaluación de cuentas, privilegios y administración;
- copias de seguridad, restauración, RTO/RPO y DRP;
- análisis de puntos únicos de fallo desde la perspectiva de continuidad;
- NetBox/IPAM como apoyo al inventario formal.

### Demostraciones candidatas para Ciberseguridad

La batería definitiva dependerá de las RQ del futuro TFG, pero conviene valorar demostraciones del tipo:

1. mapa de exposición inicial por zona y comparación tras hardening;
2. vulnerabilidad seleccionada: detección → tratamiento → reescaneo;
3. escaneo/actividad controlada: generación de alerta IDS y recepción en SIEM;
4. autenticaciones fallidas controladas: evento en origen → centralización → alerta;
5. intento de acceso desde WIFI_PUBLICA/DMZ/VPN a activo crítico: bloqueo + log + correlación;
6. administración desde origen autorizado frente a origen no autorizado;
7. evaluación TLS antes/después de endurecimiento;
8. restauración de un servicio o fichero y medición del tiempo de recuperación;
9. caída de un componente y análisis del impacto/dependencias;
10. trazabilidad completa activo → amenaza → riesgo → salvaguarda → prueba → riesgo residual.

No todas deben ejecutarse. Se seleccionarán las que respondan directamente a las preguntas de investigación aprobadas y produzcan una comparación medible.


## 15. Ideas reservadas tras revisión técnica externa

Las siguientes observaciones surgieron durante la revisión final del TFG de Informática. Se conservan aquí para no perderlas y para evitar incorporarlas de forma prematura al primer TFG.

### 15.1 Identidad y acceso a red

- Evaluar **802.1X** en puertos de acceso mediante RADIUS/NPS/FreeRADIUS si las preguntas de investigación justifican control de acceso basado en identidad.
- Comparar la segmentación estática por puerto/planta con una asignación de red basada en identidad o dispositivo.
- Estudiar el problema de movilidad de usuarios entre plantas y cómo una política basada únicamente en puertos estáticos condiciona dicha movilidad.
- No implantar 802.1X solo como demostración tecnológica: deberá relacionarse con un riesgo y una mejora medible.

### 15.2 VPN, identidad y trazabilidad

La infraestructura heredará WireGuard como VPN funcional. En Ciberseguridad podrá analizarse específicamente:
- identidad de usuario frente a identidad de peer/dispositivo;
- revocación cuando un usuario causa baja o pierde un equipo;
- integración con AD/LDAP/RADIUS cuando proceda;
- trazabilidad de conexiones y eventos;
- gestión del ciclo de vida de claves/certificados;
- comparación razonada WireGuard/OpenVPN/IPsec según los requisitos de seguridad.

No se asumirá que WireGuard carece de trazabilidad: se distinguirá entre información de peer/handshake/tráfico y autenticación/auditoría centralizada de usuario.

### 15.3 Seguridad de capa 2

Evaluar, si el alcance lo requiere:
- VLAN nativa y uso residual de VLAN 1;
- listas de VLAN permitidas en trunks;
- puertos de acceso no utilizados;
- posibilidad de VLAN hopping según la configuración real;
- client isolation en WIFI_PUBLICA;
- medidas adicionales de seguridad L2 compatibles con AOS-CX.

La utilización de una VLAN nativa no utilizada (por ejemplo VLAN 999) será una medida candidata, no una mejora automática. Deberá justificarse a partir de la configuración real y validarse.

### 15.4 Seguridad de impresión y dispositivos auxiliares

Partir de VLAN60 como control heredado y estudiar:
- exposición de servicios de impresión;
- interfaces HTTP/HTTPS de administración;
- credenciales y firmware cuando sea reproducible;
- comunicaciones iniciadas desde dispositivos de impresión;
- acceso autorizado transversal frente a segmentación departamental;
- riesgos asociados a impresoras/fotocopiadoras como activos de red.

La continuidad operativa —usar otra fotocopiadora corporativa ante una avería— debe distinguirse del privilegio de administración del dispositivo.

### 15.5 DNS y servicios de infraestructura

Revisar como superficie de seguridad:
- qué clientes utilizan SRV-DC01 y cuáles OPNsense/Unbound;
- reenvío y jerarquía de resolución;
- exposición de nombres internos;
- consistencia de resolución entre zonas;
- controles frente a consultas desde segmentos no autorizados.

La arquitectura exacta deberá obtenerse de la configuración heredada; no se impondrá una cadena DNS teórica que no coincida con el laboratorio.

### 15.6 Logging, tiempo y correlación

Valorar una fuente horaria coherente para los activos del laboratorio y estudiar:
- NTP en OPNsense/AD/sistemas Linux/electrónica;
- coherencia temporal de eventos;
- syslog de OPNsense y switches;
- logs de Windows, Samba y Apache;
- correlación posterior en Wazuh/SIEM.

La sincronización temporal tiene valor especialmente cuando se pretenda demostrar una secuencia completa: evento → detección → registro → alerta → respuesta.

### 15.7 Línea base de exposición cuantificable

Antes del hardening conservar métricas que permitan una comparación posterior, por ejemplo:
- servicios/puertos visibles por zona y activo;
- rutas o flujos autorizados frente a bloqueados;
- intentos no autorizados registrados;
- vulnerabilidades confirmadas por activo y severidad;
- configuración TLS;
- cuentas/servicios administrativos expuestos;
- medidas ENS presentes/ausentes;
- riesgo inicial según la metodología adoptada.

Después del tratamiento se repetirá la misma medición para evitar conclusiones basadas únicamente en capturas visuales.

### 15.8 Evidencias heredables especialmente valiosas

Además de P01-P19, conservar antes de congelar Informática:
- XML exportado de OPNsense;
- configuraciones finales de AOS-CX;
- versiones exactas de software;
- matriz origen-destino;
- topología y direccionamiento finales;
- estados/reglas y logs representativos de default-deny;
- PCAPNG seleccionados de 802.1Q y WireGuard cuando aporten evidencia;
- inventario de servicios expuestos;
- snapshots de las VM;
- incidencias técnicas resueltas y decisiones de diseño.

Las tablas ARP y de estados pueden utilizarse como evidencia puntual, pero no sustituyen a la configuración ni a las pruebas reproducibles.

### 15.9 Recuperación y resiliencia

Para Ciberseguridad puede ampliarse P19 hacia un estudio real de recuperación:
- restauración de configuración OPNsense;
- recuperación de configuración de switches;
- restauración de servicio o fichero;
- RTO/RPO;
- impacto de SPOF;
- comprobación funcional posterior a la restauración.

Esto permite diferenciar la mera existencia de copias de seguridad de una capacidad de recuperación realmente probada.

### 15.10 Ideas que se mantienen fuera de Ciberseguridad salvo justificación

- overhead/MTU y rendimiento de WireGuard: preferentemente Telemática/redes;
- comportamiento detallado de sesiones TCP y convergencia Multi-WAN: preferentemente Telemática/redes;
- SD-WAN, SLA, jitter, pérdida y selección dinámica de enlaces: Telemática/redes;
- OSPF/BGP en la topología actual: no añadir sin necesidad arquitectónica;
- inspección TLS MITM generalizada: descartar salvo que una pregunta de investigación futura la haga imprescindible.

## 16. Principio de transición desde Informática

El estado final de Informática se denominará **línea base funcional y segmentada**, no «línea base segura». El TFG de Ciberseguridad deberá determinar mediante evidencias qué nivel de exposición y riesgo presenta esa infraestructura, aplicar controles seleccionados y medir de nuevo.

La comparación deseada será:

**baseline funcional → evaluación de seguridad → riesgo/hallazgo → control → validación → métrica posterior → riesgo residual**.

De esta forma, las características heredadas —VLAN, DMZ, VPN, default-deny, doble WAN— no se presentan de nuevo como trabajo de Ciberseguridad. El nuevo valor académico estará en evaluarlas, detectar limitaciones, reforzarlas y demostrar de forma medible el efecto de las medidas aplicadas.


## 17. Observaciones de operación municipal para reutilizar en Ciberseguridad

Durante una revisión informal con personal con experiencia en infraestructura municipal se plantearon varias observaciones que conviene conservar como hipótesis y decisiones futuras, no como requisitos ya implementados.

### 17.1 Directorio Activo y separación de roles

En un entorno real se recomienda evitar concentrar servicios de aplicación, archivos, impresión o bases de datos en el controlador de dominio. Como posible evolución del banco de pruebas se valorará:
- segundo controlador de dominio para redundancia del servicio de identidad;
- separación de roles entre DC, archivos, impresión, base de datos y aplicaciones;
- análisis de dependencias cuando falla un DC;
- evaluación de DC físico + DC virtual frente a otras estrategias de disponibilidad.

La arquitectura concreta deberá responder al análisis de riesgos y a los recursos disponibles; no se considerará automáticamente obligatorio reproducir dos DC en el TFG.

### 17.2 Servidores de aplicación y bases de datos

Un escenario municipal realista puede incluir servicios internos adicionales, por ejemplo:
- servidor de aplicaciones;
- base de datos SQL Server/MariaDB;
- aplicaciones administrativas heredadas.

Estos activos pueden enriquecer el futuro análisis de riesgos al introducir dependencias aplicación↔base de datos↔identidad, pero solo se incorporarán si permiten estudiar controles o riesgos relevantes. No se añadirán servidores únicamente para aumentar el inventario.

### 17.3 Virtualización y Proxmox

Se ha propuesto como posible arquitectura real el uso de Proxmox/Debian como hipervisor para alojar DC secundario, impresión u otros servicios. Para Ciberseguridad puede estudiarse la capa de virtualización como activo y superficie de riesgo, pero no es necesario migrar el laboratorio heredado de VMware salvo que exista una RQ específica que lo justifique.

### 17.4 Copias de seguridad, NAS y regla 3-2-1

La ausencia de un NAS/servidor de backup dedicado en Informática se mantiene como delimitación de alcance. En Ciberseguridad/continuidad se valorará:
- repositorio local de backup/NAS;
- copia externa o cloud;
- regla 3-2-1 como principio a contrastar con los requisitos aplicables;
- segregación y protección de copias;
- restauración real;
- RTO/RPO;
- riesgo de ransomware y acceso a repositorios de backup.

No bastará con afirmar que existen copias: se deberá demostrar capacidad de recuperación.

### 17.5 Publicación web: DMZ local frente a cloud

SRV-WEB01 se hereda como activo experimental porque permite validar DMZ, exposición controlada y aislamiento. No implica recomendar que un Ayuntamiento aloje necesariamente su web pública en local.

En el TFG de Ciberseguridad podrá compararse conceptualmente:
- hosting/servicio cloud gestionado;
- publicación on-premise en DMZ;
- reparto de responsabilidades;
- superficie expuesta;
- dependencia del proveedor;
- registro, backup y continuidad.

La decisión se analizará por riesgo y requisitos, no por preferencia tecnológica.

### 17.6 Impresión

El servidor de impresión representativo puede utilizarse para estudiar la separación entre:
- servicio/cola de impresión;
- dispositivos de VLAN60;
- usuarios corporativos;
- administración de impresoras.

Si se utiliza CUPS, deberá documentarse como servicio real y no como mera simulación conceptual.

### 17.7 Acceso remoto

La experiencia operativa aportada con OpenVPN se conservará como referencia práctica para la futura comparación con WireGuard. Se estudiará especialmente si la necesidad principal es túnel site-to-site permanente o acceso temporal de usuarios y qué requisitos existen de autenticación, revocación, auditoría y rendimiento.

## 18. Realismo del escenario inicial

Al describir el estado previo del Ayuntamiento puede ser razonable representar la existencia de aplicaciones o servicios internos heredados, ya que la modernización de red no implica que antes no existieran sistemas corporativos. Sin embargo, no se inventarán servidores ni aplicaciones como hechos observados.

Si se incorporan al escenario inicial, se presentarán explícitamente como **supuestos de modelado del caso ficticio**, por ejemplo un servidor de aplicaciones municipal heredado, y se explicará que quedan fuera de la implementación experimental cuando no sean necesarios para las RQ.

Este criterio permite aumentar el realismo del caso sin falsear evidencias ni obligar a desplegar servicios que no aportan valor experimental.
