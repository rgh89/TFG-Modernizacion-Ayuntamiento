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
- [ ] RQ1-RQ3 y correspondencia con H1-H3.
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
- [ ] OPNsense: em0 WAN/VMnet8; em1 LAN auxiliar/VMnet1; em2 trunk SW-CPD; em3 WAN_BACKUP/VMnet9.
- [ ] No describir em3 como VLAN70.
- [ ] Revisar VLAN10-100, gateways y direccionamiento final.
- [ ] Gestión: SW-CPD .70.10; SW-PB .70.11; SW-P1 .70.12; SW-P2 .70.13.
- [ ] No introducir SW-PL.
- [ ] PC-IT .30.10; DC01 .50.10; FS01 .50.11; WEB01 .100.10.
- [ ] WEB01 debe aparecer en DMZ/VLAN100.
- [ ] Confirmar el mecanismo real de impresión antes de nombrar CUPS/RAW/LPR/GPO.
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
- [ ] P01 topología/inventario.
- [ ] P02 VLAN.
- [ ] P03 trunk OPNsense-SW-CPD.
- [ ] P04 trunks a plantas.
- [ ] P05 gestión VLAN70.
- [ ] P06 DHCP WiFi.
- [ ] P07 AD/DNS.
- [ ] P08 Debian integrado en AD.
- [ ] P09 Samba autorizado.
- [ ] P10 Samba denegado/permisos.
- [ ] P11 administración autorizada.
- [ ] P12 default-deny.
- [ ] P13 impresión segmentada.
- [ ] P14 WiFi pública aislada + Internet.
- [ ] P15 WiFi corporativa.
- [ ] P16 DMZ.
- [ ] P17 WireGuard.
- [ ] P18 failover/failback.
- [ ] P19 persistencia/reproducibilidad.
- [ ] Para cada PXX registrar esperado, observado, PASS/FAIL, evidencia y RQ/H cuando proceda.
- [ ] No repetir pruebas ya validadas salvo necesidad de evidencia.
- [ ] Nmap solo focalizado si refuerza verificación de exposición.
- [ ] P18: medir recuperación/pérdidas solo si es reproducible.
- [ ] No añadir iperf3 sin una pregunta/métrica de rendimiento.

## 6. Evidencias
- [ ] Revisar registro maestro antes de asignar nuevos EV.
- [ ] Guardar interfaces/VLAN, aliases, reglas representativas, gateways/WAN_FAILOVER, WireGuard y DNS cuando sean evidencia.
- [ ] Guardar VLAN/trunks y configuración relevante de Aruba.
- [ ] Incorporar capturas PC-IT→DC01 como candidata P07 tras asignar EV correcto.
- [ ] No considerar incidencia el timeout producido porque DC01 estaba apagado.
- [ ] Evitar capturas redundantes.
- [ ] Wireshark solo cuando aporte evidencia.
- [ ] Sanear información sensible en capturas y exports.

## 7. Resultados, discusión y cierre académico
- [ ] Completar Experimentos y resultados solo con P01-P19 consolidados.
- [ ] Separar pruebas de RQ/H de pruebas complementarias.
- [ ] Calcular cumplimiento por RQ/H con datos reales.
- [ ] No inventar porcentajes.
- [ ] RQ1/H1: P02-P05.
- [ ] RQ2/H2: P07-P13 y P16-P17 cuando corresponda.
- [ ] RQ3/H3: P06, P14, P15.
- [ ] P18 sigue como disponibilidad complementaria.
- [ ] P19 cubre persistencia/reproducibilidad.
- [ ] Discusión: esperado frente a observado, desviaciones y limitaciones.
- [ ] Conclusiones solo tras resolver H1-H3.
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
- [ ] Configuración final Aruba y persistencia con write memory.
- [ ] Registrar versiones finales de VMware, OPNsense, AOS-CX y sistemas.
- [ ] Revisar enlaces internos.
- [ ] Revisar que el material entregable no exponga información sensible.
- [ ] Decidir acceso del tutor/tribunal al repositorio.
- [ ] Registrar commit/release final usado para la entrega.

## 9. VM, Drive y conservación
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
- [ ] Antes de cerrar P19, comprobar que las VM conservadas arrancan y pueden administrarse.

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
- [ ] Comprobar que la memoria coincide con el commit final.
- [ ] Conservar copia de memoria, repositorio, configuraciones, evidencias y VM.
