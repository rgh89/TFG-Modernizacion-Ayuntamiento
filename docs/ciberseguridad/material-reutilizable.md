# Material reutilizable para el futuro TFG de Ciberseguridad

## Finalidad

Este documento recoge, de forma progresiva, decisiones, configuraciones, incidencias y evidencias del TFG de Ingeniería Informática que pueden reutilizarse posteriormente como punto de partida para un TFG específico de Ciberseguridad.

El objetivo es evitar reconstruir el escenario desde cero. El TFG actual sigue centrado en diseño, implementación y validación de la infraestructura; el futuro trabajo de Ciberseguridad podrá analizar formalmente sus activos, amenazas, riesgos, medidas de protección, continuidad y adecuación al ENS/MAGERIT.

## 1. Escenario y activos ya identificados

El escenario municipal ya proporciona activos susceptibles de inventario y clasificación:
- firewall OPNsense;
- switches gestionados SW-CPD, SW-PB, SW-P1 y SW-P2;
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

La arquitectura definida separa funciones mediante nueve VLAN:
- VLAN10 PLANTA_BAJA;
- VLAN20 PLANTA_1;
- VLAN30 PLANTA_2;
- VLAN40 POLICIA;
- VLAN50 SERVIDORES;
- VLAN60 IMPRESORAS;
- VLAN70 GESTION;
- VLAN80 WIFI_CORP;
- VLAN90 WIFI_PUBLICA.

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
