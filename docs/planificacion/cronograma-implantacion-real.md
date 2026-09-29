# Cronograma de implantación real en el Ayuntamiento

## 1. Objeto

Este documento describe cómo se planificaría la implantación real de la solución diseñada en el TFG **“Diseño e implementación de una red segmentada y segura para un entorno municipal”**.

El cronograma de implantación es independiente del cronograma académico del TFG. Su finalidad es trasladar el diseño validado en laboratorio a un escenario municipal real, reduciendo el impacto sobre los usuarios y manteniendo la posibilidad de reversión ante una incidencia grave.

La duración propuesta es **orientativa: 9 semanas**, susceptible de ajustarse tras la toma de requisitos y el inventario real.

## 2. Principios de ejecución

- Evitar una migración completa de la red en una única intervención.
- Preconfigurar y probar los equipos antes de instalarlos en producción.
- Migrar por bloques funcionales y plantas.
- Mantener ventanas de mantenimiento para actuaciones con posible pérdida de servicio.
- Validar cada fase antes de avanzar a la siguiente.
- Mantener copia de las configuraciones anteriores y un procedimiento de reversión.
- Coordinar especialmente las actuaciones sobre servicios críticos y Policía Local.
- Documentar cambios, pruebas, incidencias y configuración final.
- Aplicar mínimo privilegio y segmentación desde el diseño, no como corrección posterior.

## 3. Cronograma general

| Semana | Fase | Actividades principales | Resultado / hito |
|---|---|---|---|
| 1 | Inicio y requisitos | Reunión de arranque, responsables, alcance, horarios, servicios críticos, condicionantes y ventanas de mantenimiento | Alcance y responsables confirmados |
| 1–2 | Inventario y auditoría | Switches, AP, firewall/router, servidores, impresoras, puestos representativos, cableado, racks, direccionamiento, servicios y dependencias | Inventario y situación inicial documentados |
| 2 | Diseño detallado | Topología física/lógica, VLAN, direccionamiento, trunks, ubicación de equipos, Wi-Fi y matriz de comunicaciones | Diseño técnico aprobado |
| 3 | Plan de migración y contingencia | Orden de migración, ventanas de corte, copias de configuración, criterios de aceptación y rollback | Plan de implantación aprobado |
| 3–4 | Preconfiguración | OPNsense, switches, VLAN, trunks, DHCP, reglas, gestión, AP y configuraciones base | Equipamiento preparado fuera de producción |
| 4 | Pruebas previas | Validación de configuración, routing, DHCP, políticas, acceso a servicios y aislamiento | Autorización para despliegue |
| 5 | Implantación del núcleo/CPD | Firewall OPNsense, SW-CPD, VLAN de servidores/gestión, enlaces principales y comprobaciones | Núcleo de red operativo |
| 6 | Migración por zonas | Planta Baja, Planta 1, Planta 2 y Policía Local, con validación independiente | Red cableada segmentada |
| 7 | Wi-Fi e impresión | WIFI_CORP, WIFI_PUBLICA, AP, impresoras y restricciones de acceso | Servicios inalámbricos/periféricos operativos |
| 7–8 | Pruebas de aceptación | Comunicaciones permitidas y bloqueadas, DNS, SMB, impresión, Internet, gestión y registros | Matriz de pruebas superada |
| 8 | Puesta en producción definitiva | Correcciones, retirada de configuraciones temporales y consolidación | Solución en producción |
| 8–9 | Estabilización | Seguimiento de incidencias, logs, rendimiento y ajustes justificados | Infraestructura estabilizada |
| 9 | Entrega y cierre | Documentación, copias de configuración, inventario final, diagramas y transferencia al personal técnico | Aceptación y cierre |

## 4. Desarrollo por fases

### Fase 1. Inicio y toma de requisitos

Reunión de arranque con los responsables municipales y el personal técnico. Se confirmarán:

- departamentos y número aproximado de usuarios;
- servicios críticos;
- servidores y aplicaciones que no pueden quedar interrumpidos;
- impresoras y dispositivos de red;
- necesidades de Policía Local;
- necesidades de Wi-Fi corporativa y pública;
- horarios adecuados para las ventanas de mantenimiento;
- responsables de validar cada servicio.

**Entregable:** acta de inicio y requisitos confirmados.

### Fase 2. Inventario y auditoría de la infraestructura existente

Se realizará un inventario físico y lógico antes de modificar la red:

- switches y puertos utilizados;
- puntos de acceso;
- routers/firewall existentes;
- servidores;
- impresoras;
- racks y alimentación;
- enlaces entre plantas;
- direccionamiento actual;
- servicios de red;
- dependencias entre equipos y aplicaciones.

Se comprobará el estado del cableado existente y la viabilidad de reutilizar los enlaces Cat6 previstos en el diseño.

**Entregable:** inventario inicial y esquema de la situación de partida.

### Fase 3. Diseño técnico detallado

Se cerrará la arquitectura objetivo con las VLAN definidas en el proyecto:

| VLAN | Uso |
|---:|---|
| 10 | PLANTA_BAJA |
| 20 | PLANTA_1 |
| 30 | PLANTA_2 |
| 40 | POLICIA |
| 50 | SERVIDORES |
| 60 | IMPRESORAS |
| 70 | GESTION |
| 80 | WIFI_CORP |
| 90 | WIFI_PUBLICA |

Se documentarán direccionamiento, gateways, puertos access, trunks 802.1Q, VLAN permitidas por cada trunk, ubicación de AP y política de comunicaciones.

**Hito:** aprobación del diseño antes de adquirir/configurar definitivamente los equipos.

### Fase 4. Plan de migración, contingencia y reversión

Antes de intervenir en producción se preparará:

- orden exacto de actuaciones;
- ventana de mantenimiento;
- copia de configuraciones actuales;
- identificación de cambios reversibles;
- procedimiento de vuelta a la situación anterior;
- pruebas mínimas que deben superarse tras cada cambio;
- responsables que autorizan continuar o revertir.

No se continuará con el siguiente bloque si el anterior no supera sus pruebas esenciales.

**Entregable:** plan de migración y rollback.

### Fase 5. Preconfiguración

Siempre que sea posible, los equipos se configurarán antes de conectarlos a producción.

Se prepararán:

- firewall OPNsense;
- interfaces VLAN;
- gateways;
- DHCP de WIFI_CORP y WIFI_PUBLICA;
- reglas de firewall;
- SW-CPD;
- switches de planta;
- trunks;
- puertos access;
- VLAN70 de gestión;
- configuración lógica de los AP.

La preconfiguración reduce el tiempo de indisponibilidad durante la implantación.

### Fase 6. Pruebas previas

Antes de migrar usuarios reales se validará una muestra representativa:

- obtención de direccionamiento;
- acceso al gateway;
- resolución DNS;
- acceso a servidor de ficheros;
- impresión;
- acceso a Internet;
- aislamiento entre VLAN;
- acceso administrativo restringido;
- aislamiento de WIFI_PUBLICA.

Los resultados se registrarán para poder compararlos posteriormente con las pruebas de producción.

### Fase 7. Implantación del núcleo y CPD

Orden orientativo:

1. Preparación física y comprobación de alimentación.
2. Instalación/conexión del firewall OPNsense.
3. Instalación/configuración de SW-CPD.
4. Activación del trunk OPNsense ↔ SW-CPD.
5. Activación de VLAN necesarias.
6. Conexión de servidores y servicios representativos.
7. Activación de VLAN70 de gestión.
8. Comprobación de los trunks hacia los switches de planta.
9. Pruebas del núcleo antes de migrar usuarios.

**Hito:** núcleo operativo y validado.

### Fase 8. Migración por plantas y áreas

La migración se realizará por bloques para limitar el impacto:

1. **Planta Baja.**
2. **Planta 1.**
3. **Planta 2 / Informática.**
4. **Policía Local**, en ventana coordinada específicamente con el responsable del servicio.

En cada bloque:

1. se habilita el trunk correspondiente;
2. se comprueban las VLAN permitidas;
3. se configuran/activan puertos access;
4. se conectan equipos representativos;
5. se verifica direccionamiento;
6. se comprueban DNS, servidores, impresión e Internet;
7. se comprueba el aislamiento;
8. se registra el resultado;
9. se autoriza el paso al siguiente bloque.

### Fase 9. Wi-Fi e impresoras

Se desplegarán/validarán:

- SSID corporativo asociado a VLAN80;
- SSID público asociado a VLAN90;
- gestión de AP mediante VLAN70;
- impresoras mediante VLAN60.

WIFI_CORP dispondrá únicamente de las comunicaciones internas justificadas. WIFI_PUBLICA deberá permanecer aislada de las redes municipales y disponer únicamente de los servicios necesarios para acceso a Internet.

### Fase 10. Pruebas de aceptación

Las pruebas finales se basarán en la matriz P01–P19 del proyecto, adaptándola al entorno real.

No se comprobarán únicamente comunicaciones permitidas. También se verificarán explícitamente comunicaciones que **deben ser bloqueadas**.

Ejemplos:

- WIFI_CORP → DNS corporativo: permitido.
- WIFI_CORP → servidor SMB: permitido.
- WIFI_CORP → impresoras: permitido.
- WIFI_CORP → gestión: bloqueado salvo excepción justificada.
- WIFI_PUBLICA → Internet: permitido.
- WIFI_PUBLICA → servidores: bloqueado.
- WIFI_PUBLICA → impresoras: bloqueado.
- WIFI_PUBLICA → gestión: bloqueado.
- Usuario ordinario → gestión: bloqueado.
- Equipo autorizado de Informática → gestión: permitido.

Se conservarán logs y evidencias de las pruebas.

### Fase 11. Puesta en producción y estabilización

Tras superar las pruebas:

- se retirarán reglas y configuraciones temporales;
- se comprobará que no existen permisos excesivos;
- se guardarán configuraciones definitivas;
- se monitorizarán incidencias;
- se revisarán logs;
- se realizarán únicamente ajustes documentados y justificados.

Durante el periodo de estabilización se mantendrá seguimiento reforzado de los servicios críticos.

### Fase 12. Entrega y cierre

El Ayuntamiento recibirá, al menos:

- topología física y lógica final;
- tabla de VLAN y direccionamiento;
- inventario actualizado;
- tabla de puertos de los switches;
- relación de trunks y VLAN permitidas;
- matriz de reglas de firewall;
- copias de seguridad de configuraciones;
- matriz y resultados de pruebas;
- relación de incidencias y cambios realizados;
- procedimiento básico de operación/recuperación;
- documentación de administración;
- recomendaciones de evolución futura.

Las credenciales y secretos no se incorporarán a documentación pública ni al repositorio académico.

## 5. Plan de reversión

Una implantación real debe contemplar que una fase pueda fallar.

Antes de cada cambio crítico:

1. realizar copia de la configuración vigente;
2. registrar cableado/puertos afectados;
3. comprobar que se dispone de acceso administrativo alternativo;
4. definir el tiempo máximo aceptable de resolución;
5. establecer el punto a partir del cual se decide revertir.

Se considerará la reversión cuando una incidencia impida prestar un servicio crítico y no pueda resolverse dentro de la ventana de mantenimiento acordada.

La reversión podrá consistir, según la fase, en restaurar configuración, reconectar el enlace anterior o devolver temporalmente los equipos afectados al esquema previo.

Tras una reversión se documentará la causa antes de programar un nuevo intento.

## 6. Responsabilidades orientativas

| Actor | Responsabilidad |
|---|---|
| Responsable municipal del proyecto | Aprobar alcance, ventanas de mantenimiento y aceptación |
| Personal de Informática | Facilitar inventario, validar servicios y participar en administración |
| Responsable técnico de implantación | Diseño, configuración, migración, pruebas y documentación |
| Responsable de Policía Local | Coordinar ventana y validar servicios de su área |
| Responsables de departamentos | Confirmar funcionamiento de aplicaciones/servicios representativos |
| Proveedor/instalador, si procede | Instalación física, cableado y equipamiento contratado |

En un Ayuntamiento pequeño algunos roles podrán recaer sobre las mismas personas.

## 7. Hitos de control

- H1 — Requisitos confirmados.
- H2 — Inventario finalizado.
- H3 — Diseño técnico aprobado.
- H4 — Plan de migración y rollback aprobado.
- H5 — Preconfiguración y pruebas previas superadas.
- H6 — Núcleo/CPD operativo.
- H7 — Migración cableada completada.
- H8 — Wi-Fi e impresión operativas.
- H9 — Pruebas de aceptación superadas.
- H10 — Entrega documental y cierre.

## 8. Relación con el laboratorio del TFG

El laboratorio no pretende reproducir físicamente todos los puestos del Ayuntamiento. Reproduce los componentes y clientes necesarios para validar la arquitectura y las políticas.

La correspondencia será:

```text
Diseño real
    ↓
Preconfiguración
    ↓
Validación en laboratorio
    ↓
Plan de migración
    ↓
Implantación por bloques
    ↓
Pruebas de aceptación
    ↓
Estabilización
    ↓
Entrega
```

Las incidencias encontradas durante el laboratorio —mapeo de interfaces, configuración de trunks, etiquetado 802.1Q, verificación mediante MAC/ARP y diferencias entre configuración prevista y efectiva— se utilizarán como aprendizaje para justificar la necesidad de preconfiguración, validación y procedimientos de reversión.

## 9. Aspectos reutilizables para el futuro TFG de Ciberseguridad

Sin ampliar el alcance del presente TFG, durante una implantación real se conservarían evidencias que posteriormente pueden ser útiles para un análisis específico de ciberseguridad:

- inventario de activos;
- segmentación y flujos autorizados;
- principio de mínimo privilegio;
- aislamiento de la red pública;
- restricciones de administración;
- registros de tráfico permitido/bloqueado;
- incidencias de configuración;
- dependencias y servicios críticos;
- procedimientos de contingencia y reversión;
- necesidades de continuidad;
- medidas susceptibles de analizarse posteriormente mediante MAGERIT y ENS.

El análisis formal de riesgos, MAGERIT y adecuación al ENS queda fuera del alcance principal del TFG de Ingeniería Informática y se reserva como posible línea de continuidad.
