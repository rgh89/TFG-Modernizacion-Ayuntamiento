# Registro de incidencias

Este documento conserva incidencias técnicas que aportan información relevante sobre el proceso de implementación.

## INC-01 — Solapamiento de direccionamiento en VMware

**Fecha:** 24/09/2026  
**Estado:** Resuelta.

### Situación
VMnet8 utilizaba inicialmente la red `192.168.60.0/24`.

### Problema
Ese direccionamiento coincidía con la red reservada en el diseño para la VLAN 60 (IMPRESORAS), lo que podía provocar ambigüedades y conflictos durante las pruebas.

### Resolución
Se modificó VMnet8 y se asignó la red `172.16.250.0/24`.

### Resultado
La red NAT de VMware queda separada del direccionamiento interno definido para las VLAN del escenario municipal.

### Aprendizaje
La planificación del direccionamiento del entorno de virtualización debe comprobarse conjuntamente con el direccionamiento lógico de la arquitectura simulada.

## INC-02 — Operaciones de dominio bloqueadas por RPC dinámico

**Fecha:** 07/10/2026  
**Estado:** Resuelta.

### Situación
El equipo representativo de Policía alcanzaba SRV-DC01 y el puerto TCP/135 respondía, pero determinadas operaciones de dominio terminaban con el mensaje de servidor RPC no disponible.

### Diagnóstico
Se observó que el controlador de dominio utilizaba además un puerto RPC dinámico (se observó el 61870). El alias `AD_Puertos` contemplaba los puertos AD habituales, pero no el rango dinámico de Windows.

### Resolución
Se incorporó `49152:65535` al alias `AD_Puertos` de OPNsense, manteniendo la autorización limitada al flujo de Active Directory previsto.

### Resultado
Tras el cambio se completó funcionalmente el acceso al dominio desde el equipo de Policía. La validación funcional se conserva como resultado; una comprobación puntual con Test-NetConnection no fue concluyente y no se presenta como prueba positiva.

### Aprendizaje
La publicación de servicios AD entre segmentos debe contemplar las dependencias RPC dinámicas y validarse funcionalmente, no solo mediante puertos estáticos.

## INC-03 — DNS de la DMZ mediante Unbound

**Fecha:** 07/10/2026  
**Estado:** Pendiente de cierre.

### Situación
SRV-WEB01 (`192.168.100.10`) dispone de conectividad IP a Internet desde VLAN100 DMZ, pero no resolvía nombres utilizando OPNsense (`192.168.100.1`) como DNS.

### Comprobaciones realizadas
- OPNsense resuelve nombres externos desde su diagnóstico DNS.
- La regla `DMZ_DNS` permite TCP/UDP 53 desde DMZ net hacia DMZ address.
- Live View muestra las consultas DNS de `192.168.100.10` hacia `192.168.100.1:53` como PASS.
- Unbound está activo y el puerto 53 está abierto.
- Se añadió una ACL para `192.168.100.0/24`.
- La ruta por defecto de SRV-WEB01 es `192.168.100.1`.

### Solución temporal
Se configuró temporalmente `8.8.8.8` en SRV-WEB01. Con DNS externo la resolución funciona y `apt` puede acceder a repositorios.

### Pendiente
Determinar por qué Unbound no responde correctamente al cliente DMZ o justificar de forma definitiva el uso de resolutores externos para el servidor de DMZ.

## INC-04 — Anomalía transitoria de gestión en SW-PB

**Fecha:** 2026  
**Estado:** Recuperada sin causa raíz confirmada.

SW-PB llegó a no responder desde la VLAN70 pese a disponer de SVI, ruta por defecto y trunk aparentemente correctos. Se realizaron comprobaciones de ARP, MAC, trunk y conectividad sin identificar una modificación concreta que explicara la recuperación. Posteriormente los cuatro switches volvieron a ser accesibles simultáneamente desde PC-IT.

No se atribuye la resolución a un cambio no demostrado. Se conserva como limitación/incidencia del simulador virtual.

## INC-05 — WAN de respaldo sin DHCP por configuración inicial de VMnet9

**Fecha:** 08/10/2026  
**Estado:** Resuelta.

### Problema
La interfaz `WAN_BACKUP` (`em3`) de OPNsense no obtenía dirección mediante DHCP.

### Causa de laboratorio
VMnet9 no estaba proporcionando inicialmente el enlace externo esperado. Se configuró como red puenteada específicamente al adaptador Wi-Fi del anfitrión, en lugar de selección automática.

### Resultado
`WAN_BACKUP` obtuvo por DHCP `10.99.28.218/24`, gateway `10.99.28.217`, y se validó conectividad a Internet mediante ping a `8.8.8.8`.

### Aprendizaje
La segunda WAN debe comprobarse de forma independiente antes de incorporarla a una política de failover.
