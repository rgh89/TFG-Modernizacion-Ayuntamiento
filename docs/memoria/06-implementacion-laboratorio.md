# 6. Implementación del laboratorio

> Este capítulo refleja únicamente elementos ya desplegados o claramente identificados como pendientes. Los resultados experimentales se reservan para el capítulo 7.

## 6.1 Plataforma de virtualización

El laboratorio se ejecuta sobre VMware Workstation Pro en un equipo anfitrión Windows 11 Pro con 32 GB de RAM. Se utilizan redes virtuales VMware y LAN Segments para representar enlaces independientes, redes de administración y conexiones troncales.

## 6.2 Switching

Se han desplegado cuatro instancias de AOS-CX Switch Simulator 10.18.0001: SW-CPD, SW-PB, SW-P1 y SW-P2. Se configuraron las VLAN necesarias, puertos de acceso y enlaces troncales.

Las direcciones de gestión previstas son SW-CPD 192.168.70.10, SW-PB 192.168.70.11, SW-P1 192.168.70.12 y SW-P2 192.168.70.13.

Se detectó que determinados apagados del simulador podían provocar pérdida de configuración. Por ello se incorporó la comprobación de persistencia y el guardado explícito al procedimiento del laboratorio.

## 6.3 OPNsense

OPNsense Community Edition actúa como router inter-VLAN y firewall. La interfaz em2 se utiliza como padre del trunk 802.1Q y no dispone de dirección IP propia. Sobre ella se han creado y asignado las nueve interfaces VLAN.

VMnet1 se mantiene como red auxiliar de administración del laboratorio y no debe confundirse con VLAN70 GESTION.

Kea DHCP se utiliza en VLAN80 WIFI_CORP (192.168.80.50-200) y VLAN90 WIFI_PUBLICA (192.168.90.50-200).

Durante la construcción se han utilizado reglas ICMP temporales para diagnóstico. La política definitiva se cerrará antes de la batería experimental. La segunda WAN de respaldo permanece pendiente de implementación y validación.

## 6.4 Active Directory y DNS

SRV-DC01 utiliza Windows Server 2022, dirección 192.168.50.10/24 y presta AD DS y DNS. Se ha creado el dominio `aytoriesgosa.local`, junto con una estructura organizativa y grupos representativos de las áreas municipales. Se ha configurado resolución DNS interna y zona inversa para la red de servidores.

## 6.5 Servidor de ficheros

SRV-FS01 utiliza Debian con dirección 192.168.50.11/24. El equipo está integrado con el dominio y resuelve usuarios y grupos de Active Directory. Samba representa el almacenamiento corporativo con recursos comunes y departamentales y permisos diferenciados.

La configuración se considera realizada; los accesos permitidos y denegados desde clientes se comprobarán durante la validación final.

## 6.6 Clientes representativos

El laboratorio utiliza máquinas cliente para representar los segmentos funcionales sin reproducir todos los puestos del escenario. Los clientes cableados han permitido validar la llegada a sus gateways durante la fase de construcción. La unión al dominio y las pruebas finales de servicios se cerrarán en la fase experimental.

## 6.7 Wi-Fi e impresión

Las VLAN80 y 90 representan respectivamente los SSID corporativo y público. AOS-CX reproduce el transporte de VLAN y los puertos asociados, pero no emula el funcionamiento completo de los AP Aruba Instant On. Esta limitación se tendrá en cuenta al interpretar los resultados.

La validación representativa de impresión en VLAN60 y el cierre de las pruebas Wi-Fi permanecen pendientes.

## 6.8 Incidencias y trazabilidad

Las incidencias técnicas se conservan cuando ayudan a explicar una decisión o mejoran la reproducibilidad. Entre ellas se incluyen el abandono de FortiGate-VM por las limitaciones de su licencia de evaluación, el mapeo empírico de interfaces AOS-CX y los problemas de persistencia detectados tras determinados apagados.

Estas incidencias no se presentan como resultados de las hipótesis, sino como parte del proceso experimental y de las limitaciones del entorno.
