# 10. Conclusiones y líneas futuras

## 10.1 Conclusión general

El trabajo ha permitido diseñar, implementar y evaluar una arquitectura de red segmentada para un escenario municipal ficticio mediante un laboratorio virtual reproducible. La campaña P01-P19 demuestra que la combinación de VLAN, enlaces troncales, encaminamiento inter-VLAN y políticas de firewall permite separar perfiles y servicios y, al mismo tiempo, conservar las comunicaciones expresamente necesarias.

La conclusión se limita al comportamiento funcional observado. No se extrapola a rendimiento de hardware físico, seguridad integral, alta disponibilidad completa ni cumplimiento normativo.

## 10.2 Respuesta a las preguntas de investigación

**RQ1/H1.** Las pruebas P02-P05 apoyan H1. Las VLAN previstas se desplegaron, los trunks transportaron los segmentos definidos y la red de gestión permaneció diferenciada de los orígenes no autorizados evaluados.

**RQ2/H2.** Las pruebas P07-P13 y P17 apoyan H2 mediante casos positivos y negativos: servicios AD/DNS, Samba, administración, impresión y VPN funcionaron para los orígenes autorizados mientras los accesos restringidos comprobados fueron bloqueados. P16 introduce una limitación concreta: se verificaron DNAT, paso por firewall, llegada del SYN y aislamiento de DMZ, pero no una sesión HTTPS externa completa desde la WAN simulada. Por ello, la publicación externa no se presenta como plenamente validada.

**RQ3/H3.** P06, P14 y P15 apoyan H3. Las redes WIFI_CORP y WIFI_PUBLICA obtuvieron direccionamiento independiente y aplicaron políticas diferenciadas. La red pública mantuvo Internet sin acceso a los recursos internos comprobados, mientras la corporativa accedió a los servicios previstos sin disponer de acceso administrativo a la infraestructura.

**RQ4/H4.** P18 apoya H4. Ante la caída controlada de WAN_DHCP (Tier 1), WAN_BACKUP_DHCP (Tier 2) mantuvo la conectividad exterior comprobada mediante DNS y HTTPS; al recuperar el enlace principal, el sistema realizó failback automático y volvió al Tier 1. La conclusión se limita a disponibilidad básica de la salida exterior: no se midió tiempo de conmutación ni se demuestra alta disponibilidad de toda la arquitectura.

## 10.3 Cumplimiento de objetivos

Se ha caracterizado el escenario, diseñado la arquitectura, implementado el laboratorio, definido una matriz de comunicaciones y ejecutado una campaña estructurada P01-P19 con resultados esperados, observados y evidencias. También se ha documentado el entorno con el objetivo de facilitar su reconstrucción y revisión.

El resultado más relevante no es únicamente que las comunicaciones funcionen, sino que el comportamiento permitido y bloqueado pueda relacionarse con reglas, segmentos y evidencias concretas.

## 10.4 Aportaciones prácticas

El laboratorio integra en un mismo escenario switching gestionado, 802.1Q, routing inter-VLAN, firewall stateful, servicios de directorio y DNS, Samba, impresión IPP/CUPS, Wi-Fi segmentada, DMZ, WireGuard y doble WAN.

Las incidencias surgidas durante el montaje reforzaron además el diagnóstico por capas. El bucle L2 asociado a segmentos VMware y la incidencia DNS de la Wi-Fi pública muestran la importancia de observar topología, recorrido del tráfico y precedencia de reglas antes de modificar configuraciones.

## 10.5 Limitaciones

La solución se ha validado en VMware Workstation y no sobre una infraestructura municipal física. No se han evaluado carga, rendimiento, cobertura Wi-Fi, interferencias, roaming, escalabilidad ni comportamiento ante fallos simultáneos.

El laboratorio conserva puntos únicos de fallo. El Multi-WAN de P18 aporta redundancia de salida a Internet, pero no convierte la arquitectura completa en alta disponibilidad.

P16 constituye la principal limitación experimental: la topología WAN simulada permitió observar la llegada del SYN a WEB01 después del DNAT, pero no completar el establecimiento TCP desde el cliente externo. No se atribuye una causa exacta sin evidencia extremo a extremo.

El TFG tampoco constituye una auditoría de ciberseguridad ni acredita cumplimiento del Esquema Nacional de Seguridad.

## 10.6 Líneas futuras

Una primera línea consiste en utilizar esta infraestructura funcional y segmentada como punto de partida para un estudio específico de ciberseguridad: inventario de activos, análisis de riesgos, hardening, monitorización, detección y evaluación de controles, sin confundir esa ampliación con el alcance del trabajo actual.

En comunicaciones, una evolución natural sería estudiar una arquitectura multisede y mecanismos de disponibilidad más avanzados. El esquema Multi-WAN activo/pasivo podría compararse con políticas de encaminamiento diferenciadas y, posteriormente, con SD-WAN utilizando métricas reproducibles de latencia, jitter, pérdida, disponibilidad y convergencia.

También sería posible evaluar alta disponibilidad de los componentes que actualmente constituyen SPOF, especialmente firewall/gateway y electrónica central, así como sustituir decisiones propias del laboratorio —gestión HTTP o certificados autofirmados— por mecanismos adecuados para producción.

Finalmente, P16 podría repetirse en un entorno con una separación L3 externa más fiel, mediante infraestructura física o un router externo virtual correctamente aislado, para evaluar de forma independiente la publicación HTTPS de la DMZ.

## 10.7 Cierre

El desarrollo confirma el valor de combinar diseño, implementación y experimentación. La arquitectura no se considera una «red segura» en sentido absoluto; se considera una línea base funcional y segmentada cuyo comportamiento ha sido comprobado mediante una campaña trazable de pruebas y evidencias.
