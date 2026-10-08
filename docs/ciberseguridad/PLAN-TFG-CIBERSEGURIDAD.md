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
- SW-CPD, SW-PB, SW-P1 y SW-P2;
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
