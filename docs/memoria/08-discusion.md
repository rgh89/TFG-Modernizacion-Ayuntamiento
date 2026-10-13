# 8. Discusión

## 8.1 Interpretación general de los resultados

La campaña P01-P19 permite analizar la solución desde cuatro perspectivas: segmentación lógica, control de comunicaciones, separación de accesos inalámbricos y reproducibilidad/disponibilidad del entorno. Los resultados no se interpretan como una certificación de seguridad ni como una evaluación de rendimiento, sino como validación funcional de la arquitectura propuesta dentro del laboratorio.

La mayoría de las pruebas alcanzaron el comportamiento esperado. P01-P15 y P17-P19 se cerraron con resultado PASS. P16 se cerró como PARCIAL porque se demostraron el funcionamiento local de WEB01/HTTPS, la traducción DNAT, el paso del tráfico por el firewall, la llegada del SYN al servidor y el aislamiento de la DMZ, pero no se completó el establecimiento TCP desde el cliente externo simulado. Este resultado se conserva como limitación experimental y no se transforma artificialmente en un PASS.

## 8.2 RQ1 e H1 — Segmentación mediante VLAN y trunks

RQ1 estudia si una arquitectura basada en VLAN y enlaces troncales permite separar de forma reproducible los ámbitos funcionales definidos. Las pruebas P02-P05 proporcionan la evidencia principal para H1.

P02 verificó el despliegue de las VLAN previstas; P03 comprobó el trunk 802.1Q entre OPNsense y SW-CPD; P04 verificó los enlaces troncales hacia los switches de planta; y P05 demostró que la existencia de conectividad física y lógica no implica acceso indiscriminado a la red de gestión.

En conjunto, la evidencia obtenida apoya H1 en el escenario experimental. La segmentación se mantuvo a través de la infraestructura virtual y permitió separar usuarios, servicios, gestión, impresión, Wi-Fi y DMZ conforme al diseño.

## 8.3 RQ2 e H2 — Control de comunicaciones y mínimo privilegio

RQ2 analiza si la política de firewall permite los flujos autorizados y bloquea los no autorizados. P07-P13 y P16-P17 constituyen el bloque principal de contraste.

P07-P10 demostraron que la segmentación no impide prestar servicios corporativos: Policía pudo localizar el controlador de dominio y utilizar los servicios AD previstos; SRV-FS01 quedó integrado en el dominio; un usuario autorizado pudo utilizar el recurso Samba y un usuario no autorizado alcanzó el servicio SMB pero recibió denegación sobre el recurso protegido.

P11 y P12 mostraron un resultado especialmente relevante: PC-IT y PC-Urbanismo pertenecen a VLAN30, pero solo el origen administrativo pudo utilizar los servicios de gestión definidos. Por tanto, la política no se limita a confiar en la pertenencia a una VLAN, sino que combina origen y servicio.

P13 confirmó que la impresora segmentada puede utilizarse mediante IPP/TCP 631 sin abrir servicios innecesarios. P17 confirmó un criterio similar sobre WireGuard: el cliente VPN obtuvo el acceso SMB previsto e Internet a través del túnel, mientras permanecieron bloqueados los destinos internos restringidos comprobados.

P16 introduce la principal desviación. El firewall recibió y tradujo la conexión HTTPS y WEB01 recibió el SYN, pero el three-way handshake no se completó desde la topología WAN simulada. Al no haberse capturado extremo a extremo una causa única, no se atribuye el comportamiento a un componente concreto. H2 queda ampliamente apoyada por las pruebas funcionales de autorización y bloqueo, pero P16 obliga a limitar la conclusión sobre publicación externa completa.

## 8.4 RQ3 e H3 — Separación Wi-Fi corporativa y pública

P06, P14 y P15 contrastan H3. P06 verificó la asignación DHCP independiente para WIFI_CORP y WIFI_PUBLICA. P14 demostró que el cliente público podía resolver DNS y navegar por Internet mientras los servicios internos y la DMZ permanecían bloqueados. P15 mostró el comportamiento diferenciado de la red corporativa: acceso a los servicios corporativos previstos, impresión, DMZ e Internet, manteniendo bloqueada la administración de infraestructura.

Estos resultados apoyan H3: la separación en VLAN distintas permite aplicar políticas diferentes a ambos perfiles sin impedir la conectividad prevista.

## 8.5 RQ4 e H4 — Disponibilidad de la conectividad exterior

RQ4 analiza si el esquema de doble WAN permite mantener la conectividad exterior ante la indisponibilidad controlada del enlace principal y recuperar automáticamente el enlace prioritario. P18 constituye la prueba principal de contraste de H4.

En estado normal la salida utilizó WAN_DHCP (Tier 1). Tras provocar su caída, WAN_BACKUP_DHCP (Tier 2) permaneció operativo, cambió la IP pública observada y se mantuvieron DNS y HTTPS. Después de recuperar la WAN principal, el sistema volvió automáticamente al Tier 1 y recuperó la salida inicial. La evidencia obtenida apoya H4 y permite responder afirmativamente a RQ4 dentro del escenario probado.

El resultado no implica alta disponibilidad de toda la arquitectura: permanecen puntos únicos de fallo y no se midió un tiempo de conmutación reproducible ni continuidad transparente de sesiones ya establecidas.

## 8.6 Reproducibilidad como dimensión metodológica

P19 documenta la persistencia y reproducibilidad del laboratorio mediante inventario VMware, redes virtuales, asignación de interfaces, VLAN, versiones, backup de OPNsense y persistencia de la configuración AOS-CX. Esta documentación no garantiza que un tercero reproduzca de forma idéntica cada detalle del entorno, pero reduce la dependencia del laboratorio original y permite reconstruir sus elementos esenciales.

## 8.7 Incidencias y aprendizaje experimental

Las incidencias detectadas durante la implementación aportan información que una descripción puramente teórica no mostraría. INC-01 permitió localizar un bucle de capa 2 causado por la utilización de un segmento VMware compartido entre conexiones que debían ser independientes. La corrección consistió en separar los segmentos virtuales de impresora por planta; no se presenta la activación de STP como una corrección que no fue aplicada.

INC-10 mostró la importancia del orden de evaluación de las reglas del firewall. La red Wi-Fi pública tenía definida una política general de bloqueo hacia redes internas que interfería con la consulta DNS al propio firewall. La precedencia se corrigió permitiendo primero el servicio DNS necesario y aplicando después el bloqueo general.

Ambos casos refuerzan el valor del diagnóstico por capas y de conservar evidencias de los resultados negativos cuando explican una decisión de implementación.

## 8.8 Limitaciones y amenazas a la validez

El escenario es virtual, controlado y de escala reducida. Por ello, la validez externa está limitada: no se han medido carga sostenida, capacidad máxima, latencia, jitter, roaming, cobertura radioeléctrica, comportamiento de hardware físico ni convergencia bajo escenarios complejos.

La arquitectura mantiene puntos únicos de fallo, especialmente el firewall/gateway y la electrónica central. El failover WAN de P18 mejora la disponibilidad del acceso exterior, pero no elimina estos SPOF.

La gestión HTTP utilizada por OPNsense en el laboratorio y los certificados autofirmados son decisiones aceptables para el entorno experimental, no recomendaciones de despliegue en producción. Del mismo modo, el trabajo no constituye una auditoría de ciberseguridad ni demuestra adecuación o certificación respecto al ENS.

La principal limitación específica de la campaña es P16. La geometría de la WAN simulada en VMware no permitió demostrar una sesión HTTPS externa completa, aunque sí permitió localizar experimentalmente hasta qué punto progresaba la conexión. Una reproducción futura con separación L3 externa más fiel permitiría repetir esa prueba sin introducir complejidad adicional en el TFG actual.

## 8.9 Relación con los objetivos

Los objetivos de diseño, implementación, definición de la matriz de comunicaciones, ejecución de P01-P19, análisis de resultados y documentación para reproducibilidad se han abordado mediante el laboratorio y su campaña experimental. La valoración definitiva debe entenderse dentro del alcance funcional establecido: el trabajo demuestra segmentación y control de comunicaciones en el escenario estudiado, no seguridad integral, rendimiento ni disponibilidad completa.

## 8.10 Contraste con el marco tecnológico

El contraste con estándares, guías y literatura se completará al desarrollar definitivamente el capítulo 2 y la bibliografía. Este apartado deberá relacionar los resultados observados con los principios de segmentación 802.1Q, filtrado stateful, separación de WLAN y recomendaciones aplicables al contexto de administraciones locales, utilizando únicamente fuentes realmente consultadas.
