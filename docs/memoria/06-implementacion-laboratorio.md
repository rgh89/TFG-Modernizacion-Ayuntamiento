# 6. Implementación del laboratorio

> Este capítulo refleja únicamente elementos ya desplegados o claramente identificados como pendientes. Los resultados experimentales se reservan para el capítulo 7.

## 6.1 Plataforma de virtualización

El laboratorio se ejecuta sobre VMware Workstation Pro en un equipo anfitrión Windows 11 Pro con 32 GB de RAM. Se utilizan redes virtuales VMware y LAN Segments para representar enlaces independientes, redes de administración y conexiones troncales.

La WAN principal de OPNsense utiliza `em0` sobre VMnet8 y durante la validación dispone de `172.16.250.138/24`. Para representar un segundo operador se incorporó `em3` como `WAN_BACKUP`, conectada mediante la red VMware `WAN_BACKUP`, configurada en puente al adaptador Wi-Fi Realtek del anfitrión. Esta segunda interfaz obtuvo `10.99.28.218/24` con gateway `10.99.28.217`.

## 6.2 Switching

Se han desplegado cuatro instancias de AOS-CX Switch Simulator 10.18.0001: SW-CPD, SW-PBJ, SW-P1 y SW-P2. Se configuraron las VLAN necesarias, puertos de acceso y enlaces troncales.

Las direcciones de gestión son SW-CPD 192.168.70.10, SW-PBJ 192.168.70.11, SW-P1 192.168.70.12 y SW-P2 192.168.70.13. Desde PC-IT se ha validado el acceso a OPNsense y a los cuatro switches a través de VLAN70.

Se detectó que determinados apagados del simulador podían provocar pérdida de configuración. Por ello se incorporó el guardado explícito mediante `write memory` y la comprobación de persistencia al procedimiento del laboratorio. En P19 se contrastaron `running-config` y `startup-config` en los cuatro switches, sin diferencias relevantes en la configuración documentada.

## 6.3 OPNsense, segmentación y DMZ

OPNsense Community Edition actúa como router inter-VLAN y firewall. La interfaz em2 se utiliza como padre del trunk 802.1Q y no dispone de dirección IP propia. Sobre ella se han creado las VLAN funcionales del escenario y posteriormente la VLAN100 DMZ (`192.168.100.0/24`, gateway `192.168.100.1`).

VMnet1 se mantiene como red auxiliar de administración del laboratorio y no debe confundirse con VLAN70 GESTION.

Kea DHCP se utiliza en VLAN80 WIFI_CORP (`192.168.80.50-200`) y VLAN90 WIFI_PUBLICA (`192.168.90.50-200`).

La política se basa en denegación por defecto entre redes y apertura de servicios justificados. En DMZ se ha desplegado SRV-WEB01 (`192.168.100.10/24`) con Debian, Apache y OpenSSH. Se ha comprobado su salida a Internet y el bloqueo desde DMZ hacia hosts de VLAN50 y VLAN70. Desde PC-IT se han comprobado HTTP y el establecimiento de conexión SSH hacia SRV-WEB01.

La resolución DNS de SRV-WEB01 se presta mediante Unbound en OPNsense (`192.168.100.1`). Durante la implementación se produjo una incidencia en la que las consultas alcanzaban el servicio pero Unbound devolvía `SERVFAIL`. Tras habilitar Query Forwarding mediante los DNS del sistema, la consulta directa pasó a `NOERROR` y SRV-WEB01 resolvió nombres utilizando OPNsense como DNS. El uso temporal de `8.8.8.8` dejó de ser necesario.

Para el servicio web se habilitaron HTTP y HTTPS en Apache. El acceso desde las redes corporativas autorizadas se controla mediante una regla común de firewall. El certificado empleado en el laboratorio es autofirmado, por lo que el navegador muestra una advertencia de confianza, sin que ello implique un fallo de conectividad.

## 6.4 Active Directory y DNS

SRV-DC01 utiliza Windows Server 2022, dirección `192.168.50.10/24` y presta AD DS y DNS. Se ha creado el dominio `aytoriesgosa.local`, junto con una estructura organizativa y grupos representativos de las áreas municipales. Se ha configurado resolución DNS interna y zona inversa para la red de servidores.

Durante la incorporación de un cliente de Policía se identificó la necesidad del rango RPC dinámico de Windows. Se añadió `49152:65535` al alias `AD_Puertos` de OPNsense y posteriormente se completó funcionalmente el acceso al dominio. La incidencia se conserva porque demuestra la dependencia real de AD de puertos dinámicos además de los puertos estáticos habituales.

## 6.5 Servidor de ficheros

SRV-FS01 utiliza Debian con dirección `192.168.50.11/24`. El equipo está integrado con el dominio y resuelve usuarios y grupos de Active Directory. Samba representa el almacenamiento corporativo con recursos comunes y departamentales y permisos diferenciados.

La configuración se considera realizada; los accesos permitidos y denegados desde clientes se comprobarán durante la validación final.

## 6.6 VPN de acceso remoto

Se ha incorporado WireGuard en OPNsense como solución de acceso remoto. La instancia `VPN_REMOTA` utiliza `wg0`, dirección de túnel `10.10.100.1/24` y UDP/51820. Se ha generado el cliente representativo `PC-VPN-01` con `10.10.100.2/32`. La configuración final validada no depende de una clave precompartida adicional; no se documentan claves privadas.

La interfaz `wg0` se ha asignado como `VPN_WIREGUARD`. En WAN se permite únicamente la llegada UDP/51820 al servicio WireGuard. La política prevista para el usuario remoto es de mínimo privilegio: SMB hacia SRV-FS01 (`192.168.50.11:445`), bloqueo del resto de redes internas mediante el alias `IP_VLAN` y salida a Internet.

El funcionamiento quedó validado mediante handshake reciente y transferencia bidireccional. Desde PC-VPN-01 se comprobó el acceso SMB autorizado a SRV-FS01, la salida a Internet por el túnel y el bloqueo de accesos probados hacia gestión y SRV-DC01. Durante el diagnóstico se corrigieron el comportamiento `reply-to` de la WAN de respaldo, un estado residual de PSK y el gateway persistente de SRV-FS01.

## 6.7 Doble WAN y continuidad de conectividad

Se configuró un grupo de puertas de enlace `WAN_FAILOVER` con:
- Tier 1: `WAN_DHCP`, gateway `172.16.250.2`;
- Tier 2: `WAN_BACKUP_DHCP`, gateway `10.99.28.217`;
- disparo: miembro caído.

Las reglas de salida a Internet utilizan el grupo `WAN_FAILOVER`. La validación realizada se describe en el capítulo de resultados: se simuló la pérdida física de WAN1 desconectando su adaptador virtual y se comprobó la continuidad mediante WAN_BACKUP y el posterior retorno automático a WAN1.

## 6.8 Clientes representativos

El laboratorio utiliza máquinas cliente para representar los segmentos funcionales sin reproducir todos los puestos del escenario. La fotografía final de P19 documenta PC-IT-01 (`192.168.30.10/24`, VLAN30), PC-POL-01 (`192.168.40.10/24`, VLAN40), PC-WIFI-CORPORATIVO (`192.168.80.50/24`, VLAN80), PC-WIFI-PUBLICO (`192.168.90.50/24`, VLAN90) y PC-VPN-01, que utiliza `10.99.28.173/24` en la red externa observada y `10.10.100.2/32` en WireGuard.

## 6.9 Wi-Fi e impresión

Las VLAN80 y 90 representan respectivamente los SSID corporativo y público. AOS-CX reproduce el transporte de VLAN y los puertos asociados, pero no emula el funcionamiento completo de los AP Aruba Instant On. Esta limitación se tendrá en cuenta al interpretar los resultados.

La implementación de VLAN60, WIFI_CORP y WIFI_PUBLICA está realizada. En la campaña formal, P14 cerró WIFI_PUBLICA: el cliente `192.168.90.50/24` utiliza OPNsense `192.168.90.1` como gateway/DNS, dispone de navegación a Internet y queda aislado de las redes internas y de la DMZ. Durante la validación se detectó que la regla general `WIFI_PUBLICA BLOQ_IP VLAN` interceptaba inicialmente las consultas DNS al propio firewall; se priorizó el permiso DNS específico antes del bloqueo general y se validó de nuevo el comportamiento. P15 cerró también WIFI_CORP: el cliente `192.168.80.50/24` resolvió el dominio mediante SRV-DC01 y nombres externos mediante OPNsense, alcanzó SMB en FS01 e IPP/CUPS en PRN-01, accedió funcionalmente a la interfaz CUPS, mantuvo bloqueado el acceso de gestión a SW-CPD y dispuso de HTTPS hacia WEB01/DMZ e Internet. La autenticación Samba desde este cliente no unido al dominio no se utiliza como evidencia adicional; la autorización de recursos Samba se demuestra específicamente en P09/P10.

## 6.10 Incidencias y trazabilidad

Las incidencias técnicas se conservan cuando ayudan a explicar una decisión o mejoran la reproducibilidad. Entre ellas se incluyen el abandono de FortiGate-VM por las limitaciones de su licencia de evaluación, el mapeo empírico de interfaces AOS-CX, los problemas de persistencia tras determinados apagados, la necesidad de RPC dinámico para AD, la resolución DNS de la DMZ, la anomalía transitoria de SW-PBJ, la configuración del enlace WAN de respaldo, el diagnóstico de WireGuard y la interacción entre policy-routing multi-WAN y el acceso interno a la DMZ.

Estas incidencias no se presentan como resultados de las hipótesis salvo cuando forman parte de una prueba explícita; se documentan como parte del proceso experimental y de las limitaciones del entorno.


## 6.11 Persistencia y reconstrucción final

P19 completó la fotografía final del laboratorio. VMware Workstation Pro 26H1, las redes virtuales y LAN Segments, las asignaciones de FW-CPD, las VLAN de OPNsense, los cuatro switches AOS-CX, los servicios principales y los clientes representativos quedaron documentados mediante capturas verificables. Los cuatro switches guardaron su configuración y se contrastaron `running-config` y `startup-config`. OPNsense dispone además de un XML de backup final; por contener potencialmente secretos, se conserva fuera de Git salvo que se genere una copia saneada.
