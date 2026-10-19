# Lista maestra de revisión y cierre del TFG

Documento vivo para comprobar, al finalizar cada fase, que memoria, repositorio, laboratorio y evidencias permanecen coherentes.

## 1. Método de revisión
- [ ] Revisar la memoria por bloques y no cerrar apartados dependientes de resultados no consolidados.
- [ ] Clasificar cada observación: mantener, corregir texto, evidencia pendiente, cambio técnico demostrado, mejora opcional, reservar para otro TFG o descartar.
- [ ] No modificar el laboratorio por recomendaciones genéricas.
- [ ] No declarar PASS, métricas o cumplimiento sin evidencia.
- [ ] Mantener Git como trazabilidad de decisiones, incidencias y documentación.
- [ ] Comprobar que memoria, repositorio y laboratorio describen la misma arquitectura.

## 2. Memoria antes de resultados
- [ ] Agradecimientos y revisión formal.
- [ ] Introducción, motivación y contexto.
- [ ] Estado del arte con bibliografía real.
- [ ] Gap y objetivos.
- [ ] RQ1-RQ4 y correspondencia con H1-H4.
- [ ] Metodología y diseño experimental.
- [ ] Dataset: explicar que procede de P01-P19 y que 19 pruebas no equivalen a 19 muestras.
- [ ] Métricas y baseline sin inventar un antes/después no medido.
- [ ] Diseño de la solución conforme a la arquitectura real.
- [ ] Implementación del laboratorio conforme a versiones y configuración reales.
- [ ] Revisar tiempos verbales, numeración, figuras, tablas y referencias cruzadas.

## 3. Bibliografía y fuentes
- [ ] Verificar autor/organismo, título, año y URL.
- [ ] Priorizar BOE, CCN/CCN-CERT, NIST, IEEE y documentación oficial.
- [ ] Verificar ENS/RD 311/2022, Tribunal de Cuentas y cifras OBSAE.
- [ ] Revisar CCN-STIC 883 y contextualizar su fecha.
- [ ] Añadir documentación oficial de OPNsense, Aruba/AOS-CX, WireGuard, VMware y tecnologías citadas.
- [ ] Eliminar parámetros de seguimiento de URLs.
- [ ] Comprobar correspondencia entre citas y bibliografía.
- [ ] No usar revisiones externas de IA como fuente académica.

## 4. Coherencia técnica
- [ ] OPNsense: em0 WAN/VMnet8; em1 LAN auxiliar/VMnet1; em2 trunk `TRUNK-FW-SWCPD`; em3 WAN_BACKUP sobre red VMware `WAN_BACKUP` en puente Wi-Fi.
- [ ] No describir em3 como VLAN70.
- [ ] Revisar VLAN10-100, gateways y direccionamiento final.
- [ ] Gestión: SW-CPD .70.10; SW-PBJ .70.11; SW-P1 .70.12; SW-P2 .70.13.
- [ ] No introducir SW-PL.
- [ ] PC-IT .30.10; DC01 .50.10; FS01 .50.11; WEB01 .100.10.
- [ ] WEB01 debe aparecer en DMZ/VLAN100.
- [x] Impresión verificada: PRN-01 Debian 192.168.60.10/VLAN60 ejecuta CUPS; cola `PDF` mediante `cups-pdf:/`; IPP/TCP 631 es el servicio usado. TCP/9100 no tiene servicio escuchando y no se atribuye su fallo al firewall.
- [ ] Documentar DHCP y DNS solo según configuración comprobada.
- [ ] Mantener router-on-a-stick como decisión de diseño y explicar el trade-off.
- [ ] Documentar SPOF de OPNsense/SW-CPD como limitación.
- [ ] Justificar /24; VLSM solo como alternativa teórica.
- [ ] Certificado autofirmado: válido para laboratorio; PKI como producción/futuro.
- [ ] No inventar IP públicas fijas de operadores.
- [ ] Diferenciar failover implementado de PBR/SD-WAN no implementados.
- [ ] No afirmar continuidad transparente de WireGuard durante cambio de WAN.
- [ ] AP: VLAN80/90 para SSID; VLAN70 como gestión cuando corresponda.
- [ ] Diagramas: distinguir trunks/accesos y equipos reales de iconos conceptuales.

## 5. Campaña P01-P19
- [x] P01 topología/inventario: conectividad de gestión, GUI OPNsense y LLDP SW-CPD evidenciados.
- [x] P02 VLAN: VLAN10-100, VLAN por planta, trunks de distribución e interfaces OPNsense evidenciados.
- [x] P03 trunk OPNsense-SW-CPD: configuración, enlace UP y tags/parent em2 evidenciados.
- [x] P04 trunks a plantas: extremos PB/P1/P2 verificados UP, 1 Gb/s y VLAN permitidas coherentes.
- [x] P05 gestión VLAN70: PC-IT 192.168.30.10 autorizado a administrar SW-CPD 192.168.70.10 por HTTPS; PC-Intervención 192.168.20.10 y PC-Urbanismo 192.168.30.20 verificados como orígenes no autorizados. Evidencias negativas definitivas obtenidas con ping directo a SW-CPD 192.168.70.10: PC-Intervención 192.168.20.10 y PC-Urbanismo 192.168.30.20, ambos con 4/4 timeouts (100 % pérdida).
- [x] P06 DHCP WiFi: WIFI_CORP recibió 192.168.80.50/24 y WIFI_PUBLICA 192.168.90.50/24 mediante Kea; gateway/DHCP/DNS .80.1 y .90.1 respectivamente. Leases dinámicos confirmados en OPNsense. ICMP a los gateways no respondió y se conserva como observación complementaria, no como criterio de fallo de DHCP.
- [x] P07 AD/DNS: PC-POL-01 192.168.40.10 usa DNS 192.168.50.10; resolución de dominio/SRV, TCP 53/88/389/445 y `nltest /dsgetdc` validados. ICMP al DC permanece bloqueado por política y no se usa como criterio de fallo.
- [x] P08 Debian integrado en AD: SRV-FS01 192.168.50.11 validado con `net ads testjoin`, winbind/smbd activos, resolución de usuarios/grupos y conexión al dominio AYTORIESGOSA.
- [x] P09 Samba autorizado: `aytoriesgosa\\policia.tfg` accede a `\\192.168.50.11\\Policia`, crea y lee el fichero de prueba.
- [x] P10 Samba denegado/permisos: `aytoriesgosa\\intervencion.tfg` alcanza TCP/445 pero recibe acceso denegado al recurso `Policia` y al fichero creado en P09.
- [x] P11 administración autorizada: PC-IT 192.168.30.10 validó administración de OPNsense por TCP/80, SW-CPD por 443, FS01 por SSH/SMB y WEB01 por SSH/HTTPS; accesos SSH funcionales comprobados.
- [x] P12 default-deny: PC-Urbanismo 192.168.30.20 no alcanza gestión OPNsense/SW-CPD ni SSH de FS01/WEB01, pero conserva SMB autorizado a FS01. Comparación especialmente significativa al compartir VLAN30 con PC-IT.
- [x] P13 impresión segmentada: PC-IT instaló la cola IPP de PRN-01 192.168.60.10:631; CUPS procesó `PDF-4` de `informatica.TFG` y CUPS-PDF generó el `job_4.pdf` correspondiente.
- [x] P14 WiFi pública aislada + Internet: PC-WIFI-PUBLICO 192.168.90.50/24 usa gateway/DNS 192.168.90.1; DNS e Internet HTTPS/navegación validados; DC01:53, FS01:445, SW-CPD:443 y WEB01:443 bloqueados. Durante la prueba se corrigió la precedencia de la regla DNS de WIFI_PUBLICA (INC-10).
- [x] P15 WiFi corporativa: PC-WIFI-CORPORATIVO 192.168.80.50/24; DNS corporativo/DC01 y DNS externo validados; FS01 SMB/445 e impresión IPP/CUPS/631 alcanzables; CUPS accesible funcionalmente por navegador; SW-CPD/gestión 192.168.70.10:443 bloqueado; WEB01/DMZ:443 e Internet:443 permitidos. La solicitud de credenciales Samba desde un cliente no unido al dominio no se usa como evidencia de autenticación funcional.
- [x] P16 DMZ — PARCIAL: servicios web locales, aislamiento de la DMZ e identidad del cliente externo simulado verificados; DNAT TCP/443 configurado, sin publicación HTTPS extremo a extremo demostrada. No atribuir causa concreta.
- [x] P17 WireGuard — PASS: túnel activo `10.10.100.2/32`, DNS `10.10.100.1`, handshake y tráfico RX/TX; SMB a FS01:445 permitido; DC01:53 y Gestión:443 bloqueados; resolución DNS e Internet HTTPS por el túnel validados; reglas `VPN_SMB` → `VPN_BLOQ_REDES` → `VPN_INTERNET` y Live View correlacionados.
- [x] P18 failover/failback — PASS: WAN_DHCP Tier 1 y WAN_BACKUP_DHCP Tier 2; IP pública 2.155.114.153 en estado normal, 77.211.5.162 durante caída de WAN principal y retorno a 2.155.114.153 tras recuperación; DNS y HTTPS permanecieron operativos. Sin tiempo de recuperación declarado al no haberse medido de forma reproducible.
- [x] P19 persistencia/reproducibilidad — PASS: inventario VMware, redes virtuales, interfaces/VLAN OPNsense, versión y backup OPNsense documentados; configuraciones de AOS-CX guardadas desde la interfaz de administración. Sin capturas finales de write memory o startup-config.
- [ ] Para cada PXX registrar esperado, observado, PASS/FAIL, evidencia y RQ/H cuando proceda.
- [ ] No repetir pruebas ya validadas salvo necesidad de evidencia.
- [ ] Nmap solo focalizado si refuerza verificación de exposición.
- [x] P18 se utiliza para contrastar RQ4/H4; no se declara tiempo de recuperación al no haberse medido de forma reproducible.
- [ ] No añadir iperf3 sin una pregunta/métrica de rendimiento.

## 6. Evidencias
- [ ] Documentar INC01: segmento VMware de impresoras compartido conectaba PB/P1/P2, STP estaba disabled, LLDP permitió localizar la conectividad L2 no prevista; se corrigió separando los segmentos de impresora por planta y se verificó que cada switch de planta ve únicamente su trunk hacia SW-CPD. No presentar la activación de STP como corrección realizada si no se implementa.
- [ ] Revisar registro maestro antes de asignar nuevos EV.
- [ ] Guardar interfaces/VLAN, aliases, reglas representativas, gateways/WAN_FAILOVER, WireGuard y DNS cuando sean evidencia.
- [x] Guardar VLAN/trunks y configuración relevante de Aruba para P01-P04.
- [ ] Conservar nombres de evidencias P01-P04 y revisar selección final evitando duplicados.
- [x] P13: evidencias obtenidas: `P13_EV01_identidad_pcit.png`; `P13_EV01_prn01_cups_servicio_impresion.png`; `P13_EV02_conectividad_pcit_prn01_ipp.png`; `P13_EV03a_impresora_instalada_pcit.png`; `P13_EV03b_acceso_cups_desde_pcit.png`; `P13_EV04_trabajo_pcit_procesado_prn01.png`. Renumerar en el inventario final si se desea evitar dos EV01.
- [x] P05: evidencias definitivas: `P05_EV01_configuracion_pcit.png`; `P05_EV02_acceso_gestion_sw-cpd.png`; `P05_EV03_bloqueo_acceso_gestion_desde_usuario_01.png` (Intervención VLAN20 -> 192.168.70.10 bloqueado); `P05_EV03_bloqueo_acceso_gestion_desde_usuario_02.png` (Urbanismo VLAN30 -> 192.168.70.10 bloqueado).
- [x] P06: `P06_EV01_dhcp_wifi_corporativa.png` (192.168.80.50); `P06_EV03_dhcp_wifi_publica.png` (192.168.90.50); `P06_EV05_leases_dhcp_opnsense.png` (Kea confirma ambas concesiones dinámicas). Conservar `P06_EV02_gateway_wifi_corporativa.png` y `P06_EV04_gateway_wifi_publica.png` como observación complementaria de ICMP bloqueado, no como fallo de P06.
- [x] P07: conservar como evidencia positiva resolución DNS/SRV, identidad de dominio, pruebas TCP 53/88/389/445 y `nltest`; no usar el ICMP bloqueado como prueba principal.
- [x] No considerar incidencia el timeout previo producido porque DC01 estaba apagado.
- [x] P14: evidencias finales obtenidas: `P14_EV01_identidad_wifi_publica.png`; `P14_EV02_dns_internet_wifi_publica.png`; `P14_EV03_bloqueo_redes_internas_01.png`; `P14_EV03_bloqueo_redes_internas_02.png`; `P14_EV04_bloqueo_dmz_wifi_publica.png`; `P14_EV05_navegacion_internet_wifi_publica.png`; `P14_EV06_bloqueo_web_dmz_navegador.png`; incidencia DNS antes/después documentada como INC-10.
- [x] P15: evidencias obtenidas: `P15_EV01_identidad_wifi_corporativa.png`; `P15_EV02_dns_corporativo_wifi.png`; `P15_EV03_servicios_corporativos_wifi.png` (captura definitiva con FS01:445 y PRN-01:631 True); `P15_EV04_bloqueo_gestion_wifi.png`; `P15_EV05_dmz_wifi_corporativa.png`; `P15_EV06_internet_wifi_corporativa.png`; `P15_EV08_acceso_cups_wifi_corporativa.png`. La captura de solicitud de credenciales Samba se conserva solo como complementaria, no como autenticación demostrada.
- [ ] Evitar capturas redundantes.
- [ ] Wireshark solo cuando aporte evidencia.
- [ ] Sanear información sensible en capturas y exports.

## 7. Resultados, discusión y cierre académico
- [x] Completar Experimentos y resultados con P01-P19 consolidados.
- [ ] Separar pruebas de RQ/H de pruebas complementarias.
- [ ] Calcular cumplimiento por RQ/H con datos reales.
- [ ] No inventar porcentajes.
- [ ] RQ1/H1: P02-P05.
- [ ] RQ2/H2: P07-P13 y P16-P17 cuando corresponda.
- [ ] RQ3/H3: P06, P14, P15.
- [x] RQ4/H4: P18 failover/failback Multi-WAN y mantenimiento de conectividad exterior.
- [x] P19 cubre persistencia/reproducibilidad.
- [ ] Discusión: esperado frente a observado, desviaciones y limitaciones.
- [x] Conclusiones contrastadas con H1-H4 a partir de P01-P18; P19 permanece como reproducibilidad.
- [ ] Revisar Resumen/Abstract al final.

## 8. Repositorio
- [ ] Revisar README raíz.
- [ ] Revisar docs/arquitectura.
- [ ] Revisar docs/implementacion.
- [ ] Revisar docs/pruebas.
- [ ] Revisar docs/evidencias y correspondencia PXX-EV.
- [ ] Revisar docs/memoria y capítulos canónicos.
- [ ] Identificar documentos históricos/duplicados sin borrarlos a ciegas.
- [ ] Revisar documentación antigua de FortiGate.
- [ ] Revisar switching, OPNsense, clientes, servidores e inventario de VM por contenido obsoleto.
- [ ] Completar configs/ con exports finales saneados.
- [ ] Export final saneado de OPNsense.
- [x] Persistencia AOS-CX mediante interfaz de administración documentada, sin capturas de comandos CLI.
- [ ] Registrar versiones finales de VMware, OPNsense, AOS-CX y sistemas.
- [ ] Revisar enlaces internos.
- [ ] Revisar que el material entregable no exponga información sensible.
- [ ] Decidir acceso del tutor/tribunal al repositorio.
- [ ] Registrar commit/release final usado para la entrega.

## 9. VM, Drive y conservación
- [ ] Cuando la topología quede estable, crear bloque de evidencias VMW: inventario de VM, adaptadores de OPNsense, adaptadores/segmentos SW-CPD/PB/P1/P2, clientes/servidores representativos y LAN Segments/VMnet.
- [ ] Crear tabla maestra VM -> vNIC -> VMnet/LAN Segment -> puerto/conexión -> VLAN/red -> IP -> función.
- [ ] Documentar explícitamente los segmentos independientes IMPRESORA_PB, IMPRESORA_P1 e IMPRESORA_P2 aunque todos pertenezcan a VLAN60.
- [ ] Preparar copia completa de las VM del estado final.
- [ ] Crear snapshot final como apoyo, no como sustituto de la copia completa.
- [ ] Controlar caducidad aproximada de Windows Server: 31/03/2027.
- [ ] Hacer copia de preservación antes de la caducidad.
- [ ] Verificar licencias antes de compartir imágenes/VM.
- [ ] Si una VM no puede redistribuirse, facilitar configuración y procedimiento permitido.
- [ ] Documentar en Reproducibilidad la disponibilidad del material complementario en Drive.
- [ ] Comprobar permisos y funcionamiento del enlace de Drive.
- [ ] No depender de un único enlace/copia.

## 10. Accesos del laboratorio
- [ ] Mantener un inventario privado de accesos necesario para poder abrir y revisar las VM en el futuro.
- [ ] Mantener dicho inventario fuera del repositorio y de la memoria.
- [ ] Revisar que los exports y capturas de entrega estén saneados.
- [ ] Si se facilita el laboratorio al tutor/tribunal, entregar la información de acceso de forma separada y controlada.
- [x] P19: VM y servicios representativos observados en ejecución/administrables durante la recogida final de evidencias.

## 11. Diagramas y anexos
- [ ] Diagrama final de la arquitectura real.
- [ ] Etiquetar FW-CPD/OPNsense aunque se use icono genérico.
- [ ] No presentar iconos Cisco/ISA como hardware utilizado.
- [ ] No incluir IP públicas inventadas.
- [ ] Revisar si el diagrama principal debe ir sin IP y dejar direccionamiento en tabla.
- [ ] Mostrar correctamente VLAN50, VLAN100, Policía VLAN40, impresoras VLAN60 y WiFi VLAN80/90.
- [ ] Añadir matriz final de comunicaciones.
- [ ] Llevar configuraciones/tablas extensas a anexos y citarlos desde el texto.

## 12. Control de alcance
- [ ] Documentar SRV-DC01: Windows Server 2022, 192.168.50.10, VLAN50, dominio aytoriesgosa.local, roles AD DS/DNS realmente instalados, OU/usuarios/grupos representativos, equipos unidos al dominio y GPO solo si están implementadas y probadas.
- [ ] Crear evidencias de implementación AD separadas de P07: estructura AD Users and Computers, DNS y GPO únicamente si aporta evidencia real; P07 queda para validación funcional AD/DNS.
- [ ] Documentar integración FS01/Samba con dominio y permisos reales; relacionarla después con P08-P10.
- [ ] Incluir como supuesto de contexto una aplicación externa de gestión administrativa alojada por un proveedor y accesible por HTTPS; su infraestructura queda fuera del laboratorio.
- [ ] No implementar por ahora otra empresa/servidor ni VPN site-to-site solo para representar el software de gestión; reservar comunicaciones multi-sede/proveedor para Telemática salvo cambio justificado de alcance.
- [ ] Zabbix: reservar principalmente para TFG de Ciberseguridad; en Informática, como posible línea futura.
- [ ] Wireshark: usar en Informática solo en pruebas donde aporte evidencia adicional clara (p. ej. WireGuard/DNS/SMB), no de forma indiscriminada; reservar análisis más profundo para Ciberseguridad.
- [ ] No añadir HA/CARP, segundo firewall, segundo DC, PKI, SIEM, IDS/IPS, hardening sistemático o pentesting amplio sin cambio explícito de alcance.
- [ ] Reservar MAGERIT, ENS detallado, pentesting, SIEM/IDS, 802.1X/RADIUS, PKI y análisis de riesgo para Ciberseguridad.
- [ ] Reservar PBR avanzado, SD-WAN y rendimiento profundo para Telemática/futuro.
- [ ] Describir la infraestructura como banco de pruebas/línea base funcional y segmentada, no como «línea base segura».

## 13. Revisión final de entrega
- [ ] Ortografía, estilo y terminología uniforme.
- [ ] Eliminar contradicciones entre futuro/pasado.
- [ ] Eliminar texto provisional ya resuelto.
- [ ] No afirmar cumplimiento/certificación ENS.
- [ ] No atribuir a un ayuntamiento real características no verificadas.
- [ ] Revisar tablas, figuras, fuentes, bibliografía y URLs.
- [ ] Comprobar acceso a GitHub/Drive.
- [ ] **Campaña final de reproducibilidad del laboratorio antes de desmontar/modificar el entorno:** recoger una fotografía final de VMware y de la configuración real para que el tribunal pueda comprender, reconstruir y probar el laboratorio.
  - [ ] VMware: inventario de VMs, versiones, estado final y capturas de adaptadores de red.
  - [ ] Documentar cada vNIC → VMnet/LAN Segment → interfaz/puerto lógico → VLAN/red → IP → función.
  - [ ] Documentar VMnet y LAN Segments, incluidos los segmentos separados de impresoras.
  - [ ] OPNsense: export/configuración relevante de interfaces, VLAN, aliases, reglas, NAT, gateways/WAN_FAILOVER, Kea DHCP, Unbound y WireGuard, eliminando claves/secretos.
  - [x] AOS-CX: documentar VLAN, puertos access/trunk, gestión y LLDP; persistencia realizada mediante interfaz de administración, sin atribuir capturas CLI inexistentes.
  - [ ] Windows Server: evidencias/configuración reproducible de AD DS, DNS, dominio, OU/grupos/usuarios representativos y equipos unidos; GPO solo si están realmente implementadas y probadas.
  - [ ] Linux: documentar configuración relevante de Samba/Winbind, CUPS/IPP y Apache/WEB01.
  - [x] Crear `docs/implementacion/GUIA-REPRODUCCION-LABORATORIO.md` con requisitos, versiones, orden de construcción, direccionamiento, redes VMware, configuración de equipos y procedimiento para ejecutar P01-P19.
  - [x] Separar evidencias de funcionamiento P01-P19 de evidencias de construcción/reproducibilidad mediante plan/registro de evidencias y guía P19.
  - [x] P19 cierra persistencia y reproducibilidad y contrasta el estado documentado con el laboratorio final.
  - [ ] No incluir contraseñas, claves privadas de WireGuard ni otros secretos en Git.
- [ ] Comprobar que la memoria coincide con el commit final.
- [ ] Conservar copia de memoria, repositorio, configuraciones, evidencias y VM.
