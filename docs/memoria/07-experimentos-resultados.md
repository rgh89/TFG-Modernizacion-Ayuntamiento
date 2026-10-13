# 7. Experimentos y resultados

> Los resultados se incorporan únicamente cuando han sido observados. La campaña formal P01-P19 ha finalizado: P01-P15 y P17-P19 se cierran con PASS; P16 se cierra como PARCIAL por limitación experimental documentada.

## 7.1 Criterio de registro

Para cada prueba se documentará:
- objetivo;
- condiciones iniciales;
- procedimiento;
- resultado esperado;
- resultado observado;
- evidencia asociada;
- cumplimiento e interpretación.

## 7.2 Validaciones técnicas previas a la batería P01-P19

Durante la construcción se han obtenido validaciones funcionales que se conservarán como evidencia y que posteriormente podrán integrarse en la batería formal:

- PC-IT alcanza OPNsense y los cuatro switches por VLAN70.
- RDP desde PC-IT hacia SRV-DC01 y SSH hacia SRV-FS01 funcionaron después de colocar las reglas específicas antes del bloqueo inter-VLAN.
- El cliente de Policía pudo completar el acceso al dominio después de incorporar el rango RPC dinámico `49152:65535`.
- Desde la DMZ, SRV-WEB01 tiene conectividad a Internet y no alcanza los hosts probados de VLAN50 y VLAN70.
- Desde PC-IT se accede por HTTP a Apache en SRV-WEB01 y el servicio SSH solicita autenticación.

Estas comprobaciones no sustituyen las P01-P19 finales ni deben contarse dos veces.

## 7.3 Experimento de continuidad WAN: failover y failback

### Objetivo
Comprobar que la salida a Internet continúa disponible ante la caída de la WAN principal y que, tras su recuperación, el tráfico vuelve automáticamente al enlace prioritario.

### Configuración
El grupo `WAN_FAILOVER` utiliza:
- Tier 1: `WAN_DHCP` (`172.16.250.2`);
- Tier 2: `WAN_BACKUP_DHCP` (`10.99.28.217`);
- nivel de disparo: miembro caído.

WAN_BACKUP utiliza `em3`, obtuvo `10.99.28.218/24` por DHCP y su salida a Internet se verificó previamente mediante ping a `8.8.8.8`.

### Procedimiento y resultado observado
1. Con ambas WAN disponibles, PC-IT navegó por la WAN principal. La IP pública observada fue **2.155.114.153**.
2. Se simuló la caída física de WAN1 desconectando en VMware el adaptador asociado a VMnet8.
3. OPNsense mostró `WAN_DHCP` (Tier 1) caída y `WAN_BACKUP_DHCP` (Tier 2) activa.
4. PC-IT mantuvo acceso a Internet. La IP pública observada pasó a **77.211.5.162**, confirmando el uso de la salida de respaldo.
5. Se reconectó WAN1.
6. OPNsense volvió a mostrar ambos miembros disponibles.
7. La IP pública de PC-IT regresó a **2.155.114.153**, confirmando el failback automático al Tier 1.

### Resultado
**Cumplido.** Se validó continuidad de navegación durante la caída de WAN1 y recuperación automática de la ruta prioritaria cuando WAN1 volvió a estar disponible.

### Evidencia
Se conservarán como evidencia las capturas del grupo `WAN_FAILOVER` con Tier 1 caído/Tier 2 activo y con ambos miembros recuperados, junto con el registro de las IP públicas antes, durante y después de la incidencia.

## 7.4 Validaciones posteriores de implementación

Antes de la campaña formal P01-P19 se completaron además las siguientes validaciones funcionales:

- WireGuard completó handshake y transferencia bidireccional.
- El cliente VPN accedió por SMB a SRV-FS01, manteniéndose bloqueados los accesos probados a gestión y a SRV-DC01.
- El cliente VPN mantuvo salida a Internet por el túnel.
- WIFI_CORP y WIFI_PUBLICA quedaron configuradas con sus políticas de acceso y aislamiento.
- La VLAN60 de impresoras quedó implementada.
- El DNS de SRV-WEB01 mediante Unbound en OPNsense quedó resuelto y validado.
- El acceso corporativo a SRV-WEB01 por HTTP y HTTPS quedó validado.
- La política inter-VLAN mantiene bloqueo por defecto y excepciones explícitas para servicios autorizados.
- La configuración final de switching quedó guardada.

Estas validaciones son resultados reales de implementación, pero la campaña P01-P19 seguirá siendo el marco sistemático para seleccionar evidencias finales y vincularlas con RQ1-RQ4 e H1-H4.

## 7.5 Incidencia de policy-routing hacia DMZ

Tras incorporar el grupo WAN_FAILOVER a la regla de Internet de PLANTA_2, el acceso de PC-IT a SRV-WEB01 dejó de funcionar. Live View mostró que el tráfico destinado a 192.168.100.10 coincidía con la regla de Internet y era forzado hacia WAN.

Se comprobó que la red VLAN100 no estaba incluida en el alias IP_VLAN. Al incorporarla, el tráfico interno pasó a coincidir correctamente con el bloqueo inter-VLAN. Después se añadió una excepción explícita para el acceso web corporativo a SRV-WEB01, posteriormente centralizada mediante una Floating Rule para las redes corporativas autorizadas.

El acceso HTTP y HTTPS desde PC-IT quedó validado. Este incidente demuestra la importancia de excluir destinos internos de las reglas con policy-routing y de mantener completos los aliases usados por la política default-deny.

## 7.6 Campaña formal P01-P19: resultados consolidados

La batería se ejecutó conforme a `docs/evidencias/plan-demostraciones-P01-P19.md`. La campaña está cerrada: P01-P15 PASS, P16 PARCIAL y P17-P19 PASS.

- **P01 — PASS:** conectividad básica de gestión, acceso a OPNsense y topología LLDP del SW-CPD verificados.
- **P02 — PASS:** despliegue de VLAN10-100 y asignaciones estructurales verificadas en switching y OPNsense.
- **P03 — PASS:** trunk OPNsense-SW-CPD operativo, con enlace UP a 1 Gb/s y etiquetado VLAN sobre em2.
- **P04 — PASS:** trunks SW-CPD hacia SW-PBJ, SW-P1 y SW-P2 operativos a 1 Gb/s y con las VLAN previstas.
- **P05 — PASS:** PC-IT (192.168.30.10) accede por HTTPS a SW-CPD (192.168.70.10), mientras PC-Intervención (192.168.20.10) y PC-Urbanismo (192.168.30.20) no alcanzan 192.168.70.10 por ICMP. La comparación PC-IT/PC-Urbanismo muestra que pertenecer a VLAN30 no concede por sí mismo acceso de administración.
- **P06 — PASS:** PC-WIFI-CORPORATIVO obtuvo 192.168.80.50/24 y PC-WIFI-PUBLICO 192.168.90.50/24 por DHCP. En ambos casos el gateway, servidor DHCP y DNS corresponden a la interfaz .1 de su red. Kea DHCP confirmó simultáneamente ambas concesiones como dinámicas y asignadas. El ICMP hacia 192.168.80.1 y 192.168.90.1 no respondió; se registra como observación de política y no como fallo de DHCP.
- **P07 — PASS:** PC-POL-01 (192.168.40.10) utiliza SRV-DC01 (192.168.50.10) como DNS, resuelve el dominio y el registro SRV LDAP, alcanza TCP/53, 88, 389 y 445 y `nltest /dsgetdc` localiza correctamente el controlador de dominio. El ICMP hacia DC01 permanece bloqueado por política y no se considera fallo de AD/DNS.
- **P08 — PASS:** SRV-FS01 (192.168.50.11) mantiene integración funcional con AYTORIESGOSA.LOCAL. `net ads testjoin` devuelve `Join is OK`, winbind y smbd están activos y las consultas `wbinfo`/`getent` resuelven identidades del dominio.
- **P09 — PASS:** el usuario `aytoriesgosa\\policia.tfg` accede al recurso Samba `Policia`, crea el fichero de prueba y puede leer posteriormente su contenido.
- **P10 — PASS:** `aytoriesgosa\\intervencion.tfg` alcanza SRV-FS01 por TCP/445, pero el recurso `Policia` y el fichero creado en P09 devuelven acceso denegado. Se separa así conectividad de red de autorización a nivel de servicio.
- **P11 — PASS:** PC-IT (192.168.30.10) alcanza los servicios administrativos previstos: OPNsense por TCP/80, SW-CPD por TCP/443, SRV-FS01 por SSH/SMB y SRV-WEB01 por SSH/HTTPS. Los accesos SSH a ambos servidores fueron comprobados funcionalmente.
- **P12 — PASS:** PC-Urbanismo (192.168.30.20), aun compartiendo VLAN30 con PC-IT, no alcanza OPNsense:80, SW-CPD:443, SRV-FS01:22 ni SRV-WEB01:22, mientras conserva acceso TCP/445 a SRV-FS01. El resultado evidencia una política selectiva por origen y servicio, no una autorización general por pertenencia a VLAN.
- **P14 — PASS:** PC-WIFI-PUBLICO obtuvo `192.168.90.50/24` con gateway/DNS `192.168.90.1`; tras corregir la precedencia de la regla DNS, resolvió `google.com`, estableció TCP/443 y navegó por Internet. Se verificó el aislamiento de DC01:53, FS01:445, SW-CPD:443 y WEB01:443; el acceso HTTPS a WEB01 desde navegador terminó en timeout. La desviación DNS y su corrección se documentan como INC-10.\n- **P13 — PASS:** PC-IT instaló mediante IPP la cola `PDF` publicada por CUPS en PRN-01 (192.168.60.10, VLAN60). TCP/631 resultó alcanzable. El trabajo `PDF-4`, asociado a `informatica.TFG`, fue procesado por CUPS y CUPS-PDF generó el fichero correspondiente `job_4.pdf`. TCP/9100 no dispone de servicio escuchando en PRN-01, por lo que su conexión fallida no se interpreta como bloqueo del firewall.
- **P15 — PASS:** PC-WIFI-CORPORATIVO obtuvo `192.168.80.50/24`; resolvió `aytoriesgosa.local` mediante SRV-DC01 y nombres externos mediante OPNsense. Se verificaron DC01:53, FS01:445 y PRN-01:631 permitidos, acceso funcional a CUPS, SW-CPD/gestión:443 bloqueado, y WEB01/DMZ:443 e Internet:443 permitidos. La solicitud de credenciales Samba desde este cliente no unido al dominio no se usa como evidencia de autenticación completada, ya cubierta funcionalmente por P09/P10.

P18 y P19 quedan cerradas formalmente con resultado PASS. No se repiten validaciones previas cuando existe evidencia suficiente; las evidencias finales se seleccionan por su valor probatorio y reproducibilidad.

## 7.7 Incidencia INC-01: conectividad L2 no prevista en VMware

Durante la estabilización de la topología se observó que la red funcionaba con dos de los tres switches de planta activos, pero fallaba al arrancar simultáneamente SW-PBJ, SW-P1 y SW-P2. `show spanning-tree` mostró STP deshabilitado. La revisión LLDP confirmó los trunks esperados desde SW-CPD, pero en los switches de planta aparecían vecinos cruzados a través de los puertos destinados a impresoras.

La causa fue la asociación de las interfaces virtuales de impresora de los tres switches al mismo LAN Segment de VMware, que actuaba como un segmento Ethernet compartido y creaba conectividad L2 entre las plantas no prevista en el diseño. La corrección consistió en separar esos enlaces en segmentos independientes —IMPRESORA_PB, IMPRESORA_P1 e IMPRESORA_P2— manteniendo las impresoras en VLAN60. Tras la corrección, LLDP volvió a mostrar en cada switch de planta únicamente el trunk esperado hacia SW-CPD y la red recuperó su funcionamiento con los tres switches activos.

La activación de STP no se presenta como corrección de esta incidencia: el problema era una topología virtual incorrecta. STP podrá evaluarse separadamente como mecanismo de protección.

Los resultados agregados se calcularán únicamente a partir de pruebas realmente documentadas.


### P16 — PARCIAL: publicación HTTPS en DMZ

SRV-WEB01 (`192.168.100.10`) mantuvo Apache operativo en TCP/443 y el acceso desde una red interna expresamente autorizada resultó funcional. La publicación sobre WAN_BACKUP aplicó DNAT hacia `192.168.100.10:443` y Live View confirmó el paso permitido por OPNsense. En WEB01 se observaron conexiones en estado `SYN-RECV` procedentes del cliente externo simulado, demostrando que el SYN alcanzó el servidor. Desde WEB01 se verificó además el aislamiento hacia SRV-DC01, SRV-FS01 y Gestión.

El cliente externo simulado no completó el three-way handshake TCP. La prueba se cierra como **PARCIAL** por una limitación del entorno experimental/topología WAN simulada. Las evidencias sitúan la desviación en el camino de retorno, pero no permiten atribuir de forma concluyente una causa concreta al no haberse capturado el SYN-ACK extremo a extremo. Una reproducción completa requeriría una separación L3 externa más fiel, por ejemplo mediante un router externo físico o virtual. No se introduce esa complejidad únicamente para forzar un PASS.

### P17 — PASS: WireGuard y mínimo privilegio

PC-VPN-01 estableció correctamente el túnel WireGuard con dirección `10.10.100.2/32`, DNS `10.10.100.1`, rutas permitidas de túnel completo y handshake reciente con transferencia bidireccional. El acceso autorizado a SRV-FS01 `192.168.50.11:445` devolvió `TcpTestSucceeded: True`. Los accesos a SRV-DC01 `192.168.50.10:53` y Gestión `192.168.70.10:443` devolvieron `False`, conforme a la política de mínimo privilegio.

La resolución de `google.com` mediante `10.10.100.1` presentó un timeout inicial de dos segundos, tras el cual devolvió respuesta válida. La prueba HTTPS a `google.com:443` resultó `True` con `InterfaceAlias VPN` y origen `10.10.100.2`, por lo que la salida a Internet a través del túnel quedó demostrada. Live View mostró el flujo SMB bajo la regla `VPN_SMB` y tráfico DNS/Internet bajo `VPN_INTERNET`; la política observada conserva el orden `VPN_SMB` → `VPN_BLOQ_REDES` → `VPN_INTERNET`.

La captura previa en la que SMB resultó `False` mientras SRV-FS01 no estaba disponible no se considera incidencia ni evidencia final. P17 se cierra como **PASS**.


### P18 — PASS: failover/failback WAN (RQ4/H4)

La campaña formal confirmó `WAN_DHCP` como Tier 1 y `WAN_BACKUP_DHCP` como Tier 2. En estado normal, PC-IT (`192.168.30.10`) presentó IP pública `2.155.114.153`, DNS operativo y HTTPS funcional. Al desconectar controladamente en VMware la WAN principal, OPNsense mostró Tier 1 caído y Tier 2 operativo; PC-IT pasó a presentar la IP pública `77.211.5.162`, manteniendo DNS y `google.com:443` con resultado `True`. Tras reconectar WAN principal, ambos miembros recuperaron estado operativo y la IP pública volvió a `2.155.114.153`, manteniéndose DNS y HTTPS.

La secuencia `2.155.114.153 → 77.211.5.162 → 2.155.114.153` demuestra failover al enlace de respaldo y failback automático al enlace prioritario. DNS y HTTPS permanecieron operativos durante las comprobaciones, por lo que la evidencia apoya **H4** y permite responder afirmativamente a **RQ4** dentro del alcance experimental. No se informa de un tiempo de recuperación porque no se midió mediante un procedimiento reproducible. La prueba acredita disponibilidad básica de la conectividad exterior mediante Multi-WAN activo/pasivo, no alta disponibilidad de toda la arquitectura ni continuidad transparente de sesiones WireGuard durante el cambio de WAN. P18 se cierra como **PASS**.


### P19 — PASS: persistencia y reproducibilidad

La prueba final documentó el inventario del laboratorio sobre VMware Workstation Pro 26H1 y sus redes externas/virtuales relevantes. Se verificó VMnet8 como NAT sobre 172.16.250.0/24, WAN_BACKUP en puente con el adaptador Wi-Fi físico y el segmento `TRUNK-FW-SWCPD` para el enlace 802.1Q entre FW-CPD y SW-CPD. En OPNsense se contrastó la correspondencia em0 WAN, em1 LAN auxiliar, em2 padre de VLAN10-100, em3 WAN_BACKUP y wg0 VPN_REMOTA, junto con los gateways .1/24 de cada VLAN.

La persistencia de switching se comprobó ejecutando `write memory` en SW-CPD, SW-PBJ, SW-P1 y SW-P2 y revisando `show startup-config` en SW-CPD. También se registraron la versión de OPNsense y el mecanismo de exportación/backup de su configuración. El backup completo se conserva fuera del repositorio cuando contiene secretos; Git solo debe almacenar una versión saneada.

Con estas evidencias, P19 se cierra como **PASS**. La reproducibilidad se limita al experimento virtual documentado: bridges físicos, DHCP externo y versiones pueden variar entre anfitriones. La campaña P01-P19 queda finalizada con **P01-P15 PASS, P16 PARCIAL y P17-P19 PASS**.
