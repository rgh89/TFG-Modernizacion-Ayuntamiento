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
**Estado:** Cerrada posteriormente; resolución consolidada en INC-08.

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

### Cierre
El diagnóstico continuó posteriormente y la causa funcional quedó resuelta mediante Query Forwarding de Unbound. La resolución definitiva y sus comprobaciones se recogen en INC-08.

## INC-04 — Anomalía transitoria de gestión en SW-PBJ

**Fecha:** 2026  
**Estado:** Recuperada sin causa raíz confirmada.

SW-PBJ llegó a no responder desde la VLAN70 pese a disponer de SVI, ruta por defecto y trunk aparentemente correctos. Se realizaron comprobaciones de ARP, MAC, trunk y conectividad sin identificar una modificación concreta que explicara la recuperación. Posteriormente los cuatro switches volvieron a ser accesibles simultáneamente desde PC-IT.

No se atribuye la resolución a un cambio no demostrado. Se conserva como limitación/incidencia del simulador virtual.

## INC-05 — WAN de respaldo sin DHCP por configuración inicial de red VMware

**Fecha:** 08/10/2026  
**Estado:** Resuelta.

### Problema
La interfaz `WAN_BACKUP` (`em3`) de OPNsense no obtenía dirección mediante DHCP.

### Causa de laboratorio
La red de respaldo no estaba proporcionando inicialmente el enlace externo esperado. La configuración final utiliza la red VMware `WAN_BACKUP`, puenteada específicamente al adaptador Wi-Fi del anfitrión.

### Resultado
`WAN_BACKUP` obtuvo por DHCP `10.99.28.218/24`, gateway `10.99.28.217`, y se validó conectividad a Internet mediante ping a `8.8.8.8`.

### Aprendizaje
La segunda WAN debe comprobarse de forma independiente antes de incorporarla a una política de failover.


## INC-06 — WireGuard: retorno multi-WAN y PSK residual

**Fecha:** 08/10/2026  
**Estado:** Resuelta.

PC-VPN-01 alcanzaba WAN_BACKUP por UDP/51820, pero el handshake no se completaba. Se identificaron dos causas sucesivas. Primero, el comportamiento reply-to de la regla de WAN_BACKUP impedía el retorno esperado; al deshabilitarlo, el cliente comenzó a recibir respuesta. Después, OPNsense mantenía una PSK cargada en wg0 aunque el campo de la GUI estuviera vacío y Windows no utilizara PSK. Reiniciar WireGuard no la eliminó. Al deshabilitar el peer, aplicar y volver a habilitarlo con PSK vacía, el estado real pasó a mostrar ausencia de PSK.

El cliente mostró después un handshake reciente y transferencia bidireccional. Se validaron Internet por el túnel, SMB a SRV-FS01 y bloqueo de accesos internos no autorizados. No se almacenan claves privadas ni PSK en la documentación.

## INC-07 — Gateway incorrecto en SRV-FS01

**Fecha:** 08/10/2026  
**Estado:** Resuelta.

OPNsense permitía TCP/445 desde 10.10.100.2 a SRV-FS01 (192.168.50.11), pero la conexión terminaba en timeout. En el servidor, la consulta de ruta hacia 10.10.100.2 devolvía Network is unreachable. Se comprobó que la configuración persistente tenía por error como gateway 192.168.50.10 (SRV-DC01), en vez de 192.168.50.1 (OPNsense).

Se validó primero la hipótesis con una ruta por defecto temporal y después se corrigió /etc/network/interfaces a gateway 192.168.50.1. Tras ello, la prueba TCP/445 desde PC-VPN-01 resultó positiva.

## INC-08 — Resolución DNS de DMZ mediante Unbound

**Fecha:** 08/10/2026  
**Estado:** Resuelta.

SRV-WEB01 (192.168.100.10) no resolvía nombres mediante Unbound (192.168.100.1). Se verificaron VLAN100, puerto de acceso y trunk, aprendizaje ARP, regla DMZ_DNS en PASS y escucha de Unbound en 192.168.100.1:53 por UDP y TCP. La consulta directa a Unbound devolvía SERVFAIL, mientras que una consulta desde OPNsense a 8.8.8.8 sí resolvía correctamente.

Se habilitó Query Forwarding mediante los DNS del sistema de OPNsense. La consulta a 192.168.100.1 pasó a devolver NOERROR y SRV-WEB01 resolvió google.com utilizando 192.168.100.1 como DNS. El uso directo temporal de 8.8.8.8 dejó de ser necesario.


## INC-09 — Policy-routing hacia DMZ tras incorporar WAN_FAILOVER

**Fecha:** 08/10/2026  
**Estado:** Resuelta.

PC-IT había accedido correctamente a SRV-WEB01, pero el acceso web dejó de funcionar después de aplicar WAN_FAILOVER a la regla de salida a Internet de PLANTA_2. Live View mostró que el tráfico destinado a 192.168.100.10 coincidía con la regla de Internet y era dirigido hacia WAN.

Se comprobó que VLAN100 (192.168.100.0/24) no estaba incluida en el alias IP_VLAN. Tras incorporarla, el tráfico hacia DMZ volvió a clasificarse como tráfico interno y quedó sujeto al bloqueo inter-VLAN. Se añadió una excepción explícita para el servicio web y posteriormente se centralizó el permiso desde las redes corporativas autorizadas mediante una Floating Rule.

Se validó de nuevo el acceso HTTP y HTTPS desde PC-IT a SRV-WEB01. La incidencia muestra que las reglas con gateway explícito para multi-WAN deben excluir correctamente los destinos internos y que los aliases utilizados por la política deben mantenerse completos.

## INC-10 — Regla de aislamiento bloqueaba DNS de WIFI_PUBLICA durante P14

**Fecha:** 11/10/2026  
**Estado:** Resuelta.

Durante P14, PC-WIFI-PUBLICO obtuvo correctamente por Kea DHCP `192.168.90.50/24`, gateway y DNS `192.168.90.1`. La conectividad IP exterior estaba operativa, pero la resolución DNS fallaba.

Live View permitió identificar la causa: las consultas UDP/53 desde `192.168.90.50` hacia `192.168.90.1` coincidían con la regla `WIFI_PUBLICA BLOQ_IP VLAN` y aparecían como `block`. Por tanto, no se trataba de un fallo de Unbound, sino del orden/alcance de la política de firewall.

Se corrigió la precedencia de reglas para permitir DNS TCP/UDP 53 desde `WIFI_PUBLICA net` hacia la dirección de la propia interfaz WIFI_PUBLICA antes del bloqueo general de redes internas. Tras el cambio, `nslookup google.com` y la consulta explícita a `192.168.90.1` resolvieron correctamente; `Test-NetConnection google.com -Port 443` resultó `True` y la navegación web pública funcionó.

P14 confirmó además que WIFI_PUBLICA no alcanza DC01 `192.168.50.10:53`, FS01 `192.168.50.11:445`, SW-CPD `192.168.70.10:443` ni WEB01 `192.168.100.10:443`; el intento HTTPS a WEB01 desde navegador terminó en timeout.

Las capturas físicas del incidente recibidas conservan los nombres `INC09_EV01_dns_wifi_publica_bloqueado_firewall.png` e `INC09_EV02_dns_wifi_publica_permitido.png`; el identificador documental se normaliza como INC-10 porque INC-09 ya corresponde al incidente de policy-routing hacia DMZ.
