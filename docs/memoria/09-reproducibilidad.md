# 9. Reproducibilidad

## 9.1 Principio de reproducibilidad

La reproducibilidad del TFG se apoya en documentar suficientemente el escenario para que otra persona pueda reconstruir el laboratorio y repetir las pruebas sin disponer de las máquinas virtuales originales.

## 9.2 Elementos documentados

El repositorio conserva progresivamente la topología, direccionamiento y VLAN, mapeo de interfaces, configuraciones relevantes, versiones de software, matriz de comunicaciones, procedimiento P01-P19, incidencias y evidencias vinculadas a resultados.

No se almacenarán contraseñas, claves, licencias, ISO, OVA ni discos completos de máquinas virtuales.

## 9.3 Reconstrucción

La secuencia prevista es: preparar redes VMware y LAN Segments; desplegar OPNsense y AOS-CX; crear VLAN, puertos access y trunks; asignar gateways; desplegar servicios; aplicar la matriz definitiva de comunicaciones; preparar clientes; y ejecutar P01-P19 bajo las condiciones documentadas.

## 9.4 Dataset experimental

El TFG no parte de un dataset externo. El conjunto de datos se genera mediante los experimentos del laboratorio. Para cada caso se almacenarán, como mínimo, identificador, RQ/H relacionada, origen, destino o servicio, resultado esperado, resultado observado, cumplimiento y referencia a la evidencia.

El formato definitivo se fijará antes de la ejecución final procurando que sea legible y reutilizable, por ejemplo CSV acompañado de documentación Markdown.

No se afirmará que el dataset es público ni se asignará DOI o licencia hasta que realmente se haya preparado y publicado en condiciones adecuadas.

## 9.5 Limitaciones de reproducibilidad

La virtualización introduce diferencias respecto a una implantación física: numeración y cantidad de interfaces, comportamiento del simulador, rendimiento y ausencia de determinados dispositivos reales. Por ello, la reproducibilidad se refiere al **experimento virtual documentado**, no a una garantía de comportamiento idéntico sobre cualquier hardware de producción.


## 9.6 Validación formal P19

P19 se cierra con resultado **PASS**. La reproducibilidad del laboratorio se verificó mediante evidencias de inventario y persistencia, sin depender de las máquinas virtuales originales como única fuente de conocimiento.

### Inventario y redes VMware

La evidencia final identifica VMware Workstation Pro 26H1 y las máquinas virtuales principales: FW-CPD, SW-CPD, SW-PBJ, SW-P1, SW-P2, SRV-DC01, SRV-FS01, SRV-WEB01, PRN-01, clientes de planta/Policía/IT, clientes WIFI_CORP/WIFI_PUBLICA y PC-VPN-01. El Editor de red virtual confirma VMnet8 como NAT sobre 172.16.250.0/24 y WAN_BACKUP como red en puente sobre el adaptador Wi-Fi Realtek del anfitrión.

En FW-CPD se verificaron cuatro adaptadores VMware: WAN principal sobre VMnet8, red auxiliar sobre VMnet1, trunk dedicado mediante el LAN Segment `TRUNK-FW-SWCPD` y WAN_BACKUP sobre la red VMware homónima.

### Correspondencia lógica de FW-CPD

| vNIC / interfaz | Red VMware / función | Configuración observada |
|---|---|---|
| em0 | VMnet8 / WAN principal | DHCP |
| em1 | VMnet1 / LAN auxiliar | 192.168.29.2/24 |
| em2 | TRUNK-FW-SWCPD | padre 802.1Q de VLAN10-100 |
| em3 | WAN_BACKUP | DHCP |
| wg0 | VPN_REMOTA | 10.10.100.1/24 |

Sobre em2 se verificaron las VLAN 10 PLANTA_BAJA, 20 PLANTA_1, 30 PLANTA_2, 40 POLICIA, 50 SERVIDORES, 60 IMPRESORAS, 70 GESTION, 80 WIFI_CORP, 90 WIFI_PUBLICA y 100 DMZ, todas con gateway .1/24 en OPNsense.

### Elementos de reconstrucción

| Elemento | Red / VLAN | IP / función |
|---|---|---|
| SW-CPD | VLAN70 | 192.168.70.10 / core-distribución |
| SW-PBJ | VLAN70 | 192.168.70.11 / planta baja |
| SW-P1 | VLAN70 | 192.168.70.12 / planta 1 |
| SW-P2 | VLAN70 | 192.168.70.13 / planta 2 |
| SRV-DC01 | VLAN50 | 192.168.50.10 / AD DS y DNS |
| SRV-FS01 | VLAN50 | 192.168.50.11 / Samba |
| SRV-WEB01 | VLAN100 | 192.168.100.10 / Apache DMZ |
| PRN-01 | VLAN60 | 192.168.60.10 / CUPS |
| PC-IT-01 | VLAN30 | 192.168.30.10 / administración |
| PC-POL-01 | VLAN40 | 192.168.40.10 / Policía |
| PC-WIFI-CORPORATIVO | VLAN80 | DHCP / cliente corporativo |
| PC-WIFI-PUBLICO | VLAN90 | DHCP / cliente público |
| PC-VPN-01 | WireGuard | 10.10.100.2/32 / cliente VPN |

La configuración de los cuatro switches AOS-CX se guardó mediante `write memory`. Posteriormente se contrastaron `running-config` y `startup-config` en SW-CPD, SW-PBJ, SW-P1 y SW-P2, sin diferencias relevantes en la configuración documentada. OPNsense dispone de exportación de su configuración final; el backup completo se conserva fuera del repositorio cuando contiene secretos o credenciales y solo deben versionarse exports saneados.

### Evidencias P19

- `P19_EV01_inventario_vmware_laboratorio.png`.
- `P19_EV02_redes_vmware_vmnet.png`.
- `P19_EV03_adaptadores_vmware_opnsense.png`.
- `P19_EV04_asignacion_interfaces_opnsense.png`.
- `P19_EV05_vlans_opnsense.png`.
- Evidencias de persistencia de SW-CPD, SW-PBJ, SW-P1 y SW-P2 mediante `write memory`.
- `P19_EV07_version_opnsense.png`.
- `P19_EV08_backup_configuracion_opnsense.png`.
- `P19_EV09_startup_config_sw_cpd.png`.

La reproducibilidad se limita al escenario virtual documentado. La dependencia de bridges, adaptadores físicos, DHCP de redes externas y versiones de software puede producir direcciones o comportamiento externo distintos en otro anfitrión, sin alterar el diseño lógico del experimento.


### Evidencia ampliada de servicios y clientes

P19 incorporó además evidencias finales de los servicios representativos y de los extremos utilizados en las pruebas. SRV-DC01 se observó en `192.168.50.10/24` con roles AD DS/DNS; SRV-FS01 en `192.168.50.11/24`, con `smbd` activo y `net ads testjoin` = `Join is OK`; SRV-WEB01 en `192.168.100.10/24`, con Apache activo y sockets TCP/80 y TCP/443; y PRN-01 en `192.168.60.10/24`, con CUPS activo en TCP/631.

Los clientes representativos confirmaron PC-IT-01 `192.168.30.10/24`, PC-POL-01 `192.168.40.10/24`, PC-WIFI-CORPORATIVO `192.168.80.50/24`, PC-WIFI-PUBLICO `192.168.90.50/24` y PC-VPN-01 con red externa observada `10.99.28.173/24` y túnel WireGuard `10.10.100.2/32`. Estas evidencias documentan el escenario final sin sustituir las pruebas funcionales P07-P18.

El backup XML real de OPNsense se generó al cierre de P19. Debe conservarse como copia privada si contiene claves, hashes o credenciales; el repositorio solo debe incorporar una versión saneada.
