# Plan de ejecución real del proyecto municipal

## 1. Finalidad

Este documento describe cómo se llevaría a la realidad el proyecto **Diseño e implementación de una red segmentada y segura para un entorno municipal**, desde la preparación económica y administrativa hasta la puesta en producción, estabilización y entrega.

No representa el orden de construcción del laboratorio académico. Su finalidad es plantear una implantación profesional en un Ayuntamiento real, minimizando indisponibilidades y manteniendo capacidad de reversión.

> Los importes, plazos y decisiones de compra deberán validarse antes de una implantación real. El presupuesto técnico del TFG es orientativo y no sustituye los procedimientos administrativos de contratación que correspondan.

## 2. Punto de partida

Escenario de referencia:
- Ayuntamiento de aproximadamente 45 empleados.
- Una sede principal con Casa Consistorial y Policía Local.
- Infraestructura existente reutilizable: cableado Cat6, armarios/racks y servidor físico corporativo.
- Necesidad de sustituir una red insuficientemente segmentada por una arquitectura basada en VLAN, switching gestionado, firewall perimetral y separación entre servicios.
- Nueve VLAN previstas: Planta Baja, Planta 1, Planta 2, Policía, Servidores, Impresoras, Gestión, WiFi corporativa y WiFi pública.

## 3. Fase 0 — Preparación del proyecto y presupuesto

### 3.1. Toma de requisitos

Antes de solicitar ofertas se realizará una reunión inicial con el responsable municipal y el personal de Informática para:
- identificar número y ubicación de puestos;
- identificar servicios críticos;
- inventariar switches, AP, servidores, impresoras, racks, SAI, routers y enlaces;
- comprobar cableado y tomas existentes;
- identificar horarios y servicios que no pueden interrumpirse;
- acordar ventanas de mantenimiento;
- determinar qué infraestructura puede reutilizarse.

**Entregable:** acta de requisitos e inventario inicial.

### 3.2. Diseño preliminar

Con los requisitos anteriores se preparará:
- topología física;
- topología lógica;
- plan de VLAN y direccionamiento;
- ubicación de switches y AP;
- dimensionamiento del firewall OPNsense;
- necesidades de PoE;
- matriz inicial de comunicaciones;
- estrategia de migración.

Este diseño permitirá determinar exactamente qué debe adquirirse antes de pedir ofertas.

**Entregable:** memoria técnica preliminar.

### 3.3. Presupuesto base

La estimación económica se dividirá, como mínimo, en:
1. switching;
2. puntos de acceso;
3. servidor/appliance dedicado para OPNsense;
4. transceptores, latiguillos y pequeño material;
5. posibles actuaciones de cableado;
6. instalación física;
7. configuración y migración;
8. pruebas y puesta en marcha;
9. documentación y transferencia de conocimiento;
10. margen para contingencias, si procede.

En el estado actual del TFG existe un subtotal valorado de **4.079,55 € IVA incluido** para equipamiento ya estudiado, excluyendo todavía el servidor/appliance OPNsense, soporte, material adicional y mano de obra. Por tanto, esta cifra **no debe presentarse todavía como coste final del proyecto**.

El límite/orientación económica manejada en el diseño es de **15.000 € IVA incluido**.

### 3.4. Solicitud y comparación de ofertas

Una vez cerrado el listado de necesidades se solicitarán y compararán ofertas conforme al procedimiento administrativo que corresponda.

La comparación técnica deberá comprobar, además del precio:
- modelo exacto;
- garantía;
- plazo de suministro;
- soporte;
- compatibilidad;
- capacidad PoE;
- disponibilidad de repuestos;
- servicios de instalación/configuración incluidos.

**Hito H0:** presupuesto y alcance aprobados.

## 4. Fase 1 — Planificación detallada

Duración estimada: **1 semana**.

Antes de tocar la red existente:
- confirmar inventario real;
- etiquetar equipos y enlaces;
- documentar configuración actual;
- realizar copia de seguridad de configuraciones;
- identificar puertos utilizados;
- preparar tabla de direccionamiento;
- preparar tabla de puertos;
- cerrar matriz de firewall;
- definir responsables;
- fijar ventanas de intervención;
- preparar plan de reversión.

### Plan de reversión

Para cada cambio se conservará la configuración anterior y se establecerá un criterio de rollback.

Ejemplo: si tras migrar una zona se pierde un servicio crítico y no puede recuperarse dentro de la ventana acordada, se restaurará temporalmente la configuración previa y se analizará la incidencia fuera del horario productivo.

**Hito H1:** autorización para iniciar implantación.

## 5. Fase 2 — Recepción y preconfiguración

Duración estimada: **1 semana**.

La mayor parte de la configuración se realizará antes de intervenir sobre la red productiva.

### OPNsense
- instalación y actualización;
- interfaces WAN/LAN/trunk;
- creación de VLAN;
- direccionamiento;
- DHCP donde corresponda;
- aliases;
- reglas de firewall;
- copias de seguridad.

### Switching
- actualización de firmware cuando proceda;
- nombres de equipos;
- VLAN;
- puertos access;
- trunks;
- VLAN70 de gestión;
- PoE;
- administración segura.

### Wi-Fi
- preparación de red corporativa;
- preparación de red pública;
- asignación de VLAN;
- gestión de AP.

### Validación previa
Se realizará una prueba controlada fuera de producción para comprobar switching, etiquetado 802.1Q, DHCP, routing y reglas esenciales.

**Hito H2:** equipamiento preconfigurado y validado.

## 6. Fase 3 — Preparación del CPD

Duración estimada: **2–3 días**.

Orden propuesto:
1. revisar rack, alimentación y SAI;
2. instalar firewall OPNsense dedicado;
3. instalar/preparar SW-CPD;
4. conectar enlaces WAN;
5. establecer trunk OPNsense ↔ SW-CPD;
6. configurar VLAN70 de gestión;
7. preparar trunks hacia switches de planta;
8. conectar VLAN50 de servidores;
9. comprobar servicios corporativos.

No se migrarán todavía todos los usuarios.

**Hito H3:** núcleo de red operativo.

## 7. Fase 4 — Migración progresiva de zonas

Duración estimada: **1 semana**.

La migración se realizará por bloques para reducir el impacto.

### Bloque A — Planta Baja
- instalar/conectar SW-PBJ;
- trunk SW-CPD ↔ SW-PBJ;
- activar VLAN necesarias;
- migrar puertos;
- validar DNS, ficheros, impresión e Internet.

### Bloque B — Planta 1
Mismo procedimiento utilizando VLAN20 y las VLAN de servicio necesarias.

### Bloque C — Planta 2
Migración de VLAN30 y comprobación específica de los equipos autorizados de Informática.

### Bloque D — Policía Local
Migración a VLAN40 en una ventana acordada y comprobación específica de los servicios necesarios antes de dar la actuación por terminada.

Cada bloque tendrá:
**migración → pruebas → aceptación → siguiente bloque**.

Si falla un servicio crítico se aplicará el rollback del bloque afectado, no de toda la red.

**Hito H4:** puestos cableados migrados.

## 8. Fase 5 — Servidores, impresoras y Wi-Fi

Duración estimada: **2–3 días**.

### Servidores
- VLAN50;
- SRV-DC01;
- SRV-FS01;
- comprobación de DNS y SMB.

### Impresoras
- VLAN60;
- direccionamiento;
- prueba de impresión desde redes autorizadas;
- comprobación de bloqueo de administración desde redes no autorizadas.

### WiFi corporativa
- VLAN80;
- DHCP;
- acceso a servicios expresamente permitidos;
- Internet;
- bloqueo del resto de redes internas.

### WiFi pública
- VLAN90;
- DHCP;
- Internet;
- aislamiento de redes municipales.

**Hito H5:** servicios y redes inalámbricas operativos.

## 9. Fase 6 — Pruebas de aceptación

Duración estimada: **3–5 días**.

Se ejecutará una matriz formal de pruebas. El TFG utiliza como base las pruebas P01–P19.

Se comprobarán tanto permisos como bloqueos:
- DHCP;
- gateway;
- DNS;
- SMB;
- impresión;
- Internet;
- aislamiento entre VLAN;
- aislamiento de WiFi pública;
- acceso restringido a Gestión;
- administración desde Informática;
- comportamiento del firewall;
- registros/logs.

Cada prueba deberá registrar:
- identificador;
- origen;
- destino;
- servicio/protocolo;
- resultado esperado;
- resultado obtenido;
- evidencia;
- incidencia, si existe.

**Hito H6:** pruebas de aceptación superadas.

## 10. Fase 7 — Puesta en producción

Duración estimada: **1–2 días**, preferiblemente en ventana de bajo impacto.

Antes del corte:
- confirmar backups;
- comprobar acceso administrativo;
- confirmar contactos de responsables;
- revisar configuración final;
- verificar disponibilidad del equipamiento anterior por si fuese necesario revertir.

Durante la puesta en producción:
- activar configuración definitiva;
- retirar reglas temporales;
- comprobar enlaces y trunks;
- verificar servicios críticos;
- realizar pruebas rápidas desde cada zona;
- comprobar Internet y Wi-Fi.

No se considerará finalizada la intervención hasta validar los servicios definidos como críticos.

**Hito H7:** nueva red en producción.

## 11. Fase 8 — Estabilización

Duración estimada: **1 semana**.

Durante los primeros días:
- revisar logs;
- atender incidencias;
- comprobar DHCP;
- detectar reglas demasiado restrictivas o permisivas;
- comprobar errores de puertos/enlaces;
- validar comportamiento de Wi-Fi;
- documentar modificaciones realizadas tras la puesta en producción.

Los cambios deberán justificarse y quedar incorporados a la documentación final.

## 12. Fase 9 — Entrega al Ayuntamiento

Duración estimada: **2–3 días**.

Se entregará al personal responsable:
- topología física final;
- topología lógica;
- inventario;
- plan de direccionamiento;
- tabla de VLAN;
- tabla de puertos;
- relación de trunks;
- matriz de firewall;
- configuración respaldada de los equipos;
- procedimiento de backup/restauración;
- relación de pruebas y resultados;
- incidencias conocidas;
- procedimiento básico de operación;
- documentación de recuperación;
- recomendaciones de evolución.

Las credenciales y secretos no se incorporarán al repositorio académico.

Se realizará una sesión de transferencia de conocimiento al personal de Informática.

**Hito H8:** aceptación y cierre del proyecto.

## 13. Cronograma global orientativo

| Semana | Actuación principal |
|---|---|
| 1 | Requisitos, inventario y diseño preliminar |
| 2 | Presupuesto, ofertas y cierre técnico |
| 3 | Planificación detallada y plan de migración |
| 4 | Recepción/preconfiguración |
| 5 | CPD y núcleo de red |
| 6 | Migración por plantas y Policía |
| 7 | Servidores, impresoras y Wi-Fi |
| 8 | Pruebas y puesta en producción |
| 9 | Estabilización |
| 10 | Documentación, formación y cierre |

Los plazos de contratación y suministro pueden ampliar el calendario administrativo real y deben distinguirse del tiempo puramente técnico de implantación.

## 14. Criterio de éxito

El proyecto se considerará implantado cuando:
- las VLAN previstas estén operativas;
- el tráfico entre redes siga la matriz autorizada;
- los servicios corporativos sean accesibles desde los orígenes previstos;
- WiFi pública esté aislada;
- la red de Gestión esté restringida;
- los usuarios dispongan de conectividad normal;
- las pruebas de aceptación estén documentadas;
- exista backup de configuraciones;
- el Ayuntamiento reciba la documentación técnica final.

## 15. Relación con el laboratorio del TFG

El laboratorio reproduce y valida técnicamente los elementos esenciales del proyecto antes de una implantación real. No pretende reproducir físicamente los aproximadamente 45 puestos.

La secuencia académica permite comprobar, entre otros:
- segmentación;
- trunks 802.1Q;
- routing;
- DHCP;
- reglas stateful;
- servicios representativos;
- aislamiento;
- diagnóstico y reproducibilidad.

Las incidencias del laboratorio deben conservarse cuando aporten aprendizaje técnico. La memoria final distinguirá claramente entre **implementación validada en laboratorio** y **plan propuesto de despliegue real en el Ayuntamiento**.
