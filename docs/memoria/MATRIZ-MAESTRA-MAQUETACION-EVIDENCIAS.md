# Matriz maestra de maquetación y evidencias

> Documento de trabajo para convertir las evidencias técnicas P01-P19 en una memoria académica legible, trazable y sin capturas redundantes. No sustituye al registro maestro de evidencias ni al plan de pruebas.

## Criterio editorial

Las evidencias se distribuyen en tres niveles:

1. **Cuerpo de la memoria:** solo figuras que ayudan a comprender la arquitectura, una decisión de diseño o un resultado especialmente relevante.
2. **Anexo A — Evidencias de la campaña experimental:** selección suficiente para demostrar P01-P19 sin trasladar al cuerpo todas las capturas.
3. **Repositorio:** conjunto completo de evidencias, configuraciones, incidencias y material complementario. Una captura puede permanecer solo en Git si no añade valor académico al documento.

No se fuerza una captura por cada comprobación. Se prioriza legibilidad y trazabilidad.

## Propuesta de estructura de anexos

- **Anexo A. Evidencias de la campaña experimental**
  - A.1 P01 — Topología e inventario
  - A.2 P02 — VLAN
  - A.3 P03 — Trunk OPNsense–SW-CPD
  - A.4 P04 — Trunks de planta
  - A.5 P05 — Gestión VLAN70
  - A.6 P06 — DHCP WiFi
  - A.7 P07 — AD/DNS
  - A.8 P08 — Integración Debian–AD
  - A.9 P09 — Samba autorizado
  - A.10 P10 — Samba denegado
  - A.11 P11 — Administración autorizada
  - A.12 P12 — Default-deny
  - A.13 P13 — Impresión segmentada
  - A.14 P14 — WiFi pública
  - A.15 P15 — WiFi corporativa
  - A.16 P16 — DMZ y publicación HTTPS
  - A.17 P17 — WireGuard
  - A.18 P18 — Failover/failback
  - A.19 P19 — Persistencia y reproducibilidad
- **Anexo B. Configuraciones técnicas relevantes**
- **Anexo C. Matriz de comunicaciones y direccionamiento**
- **Anexo D. Reproducibilidad del laboratorio**

## Matriz P01-P19

| Prueba | Resultado | Selección para cuerpo | Selección para Anexo A | Material que puede quedar solo en Git | Apartado principal |
|---|---|---|---|---|---|
| P01 | PASS | Una vista/topología final del laboratorio | Evidencia de inventario, GUI/gestión y LLDP representativa | Capturas redundantes de conectividad | Diseño / implementación |
| P02 | PASS | Tabla/diagrama VLAN10-100; captura solo si mejora la explicación | VLAN de SW-CPD/OPNsense representativas | Salidas repetidas de todos los equipos | Diseño |
| P03 | PASS | No imprescindible si el diagrama explica el trunk | Enlace 1/1/1 UP y parent/tags em2 | Comprobaciones duplicadas | Implementación |
| P04 | PASS | No imprescindible | Evidencia representativa de los tres trunks de planta | Capturas equivalentes sin información adicional | Implementación |
| P05 | PASS | Comparación breve de administración autorizada frente a bloqueada | P05_EV01, P05_EV02 y bloqueos P05_EV03_01/_02 | Duplicados diagnósticos | Resultados H1/H2 |
| P06 | PASS | Tabla DHCP WiFi; figura opcional de leases Kea | P06_EV01, P06_EV03 y P06_EV05 | ICMP a gateway conservado solo como observación | Resultados H3 |
| P07 | PASS | Una figura de resolución/localización del DC si aporta legibilidad | DNS/SRV, TCP AD y nltest | ICMP bloqueado no usado como prueba positiva | Resultados H2 |
| P08 | PASS | No imprescindible | testjoin, servicios y resolución de identidades | Salidas repetidas wbinfo/getent | Resultados H2 |
| P09 | PASS | Figura candidata: acceso/escritura Samba autorizado | Configuración/acceso y fichero creado/leído | Capturas redundantes del mismo acceso | Resultados H2 |
| P10 | PASS | Figura candidata junto a P09 para contraste | TCP/445 alcanzable + acceso denegado | Repeticiones del mismo error | Resultados H2 |
| P11 | PASS | Tabla de servicios administrativos autorizados | Pruebas TCP y SSH representativas | Sesiones SSH duplicadas | Resultados H2 |
| P12 | PASS | Figura/tabla comparativa PC-IT vs Urbanismo | Bloqueos de gestión/SSH y SMB permitido | Timeouts redundantes | Resultados H2 |
| P13 | PASS | Figura candidata de CUPS/trabajo procesado | P13_EV01/02/03a/03b/04 seleccionadas por legibilidad | TCP/9100 fallido como nota técnica, no figura principal | Resultados H2 |
| P14 | PASS | Figura candidata: navegación pública + aislamiento | P14_EV01-06; INC-10 solo si se documenta la incidencia | Capturas de diagnóstico redundantes | Resultados H3 |
| P15 | PASS | Figura candidata: servicios corporativos permitidos/bloqueo gestión | P15_EV01-06 y EV08 según legibilidad | Prompt de credenciales Samba no usado como autenticación | Resultados H3 |
| P16 | PARCIAL | Sí: una figura que explique la limitación experimental | P16_EV01-04 y P16_DIAG01 SYN-RECV | Diagnósticos que no prueben una causa exacta | Resultados / limitaciones |
| P17 | PASS | Sí: estado WireGuard + política de mínimo privilegio | P17_EV01-06, priorizando handshake, SMB, bloqueos e Internet | Pruebas previas con FS01 apagado | Resultados H2 |
| P18 | PASS | Sí: secuencia normal → failover → failback | P18_EV01-07 | Capturas intermedias complementarias | Resultados H4 / disponibilidad exterior |
| P19 | PASS | Una vista final de VMware/reproducibilidad | P19_EV01-09 y selección de equipos/servicios | Inventario exhaustivo si hace el anexo ilegible | Reproducibilidad |

## Figuras candidatas para el cuerpo principal

La numeración definitiva se realizará al maquetar el documento; no asignar números manuales todavía.

- Topología lógica final.
- Arquitectura VMware y relación OPNsense–SW-CPD–switches de planta.
- Segmentación VLAN / esquema de direccionamiento, si no se resuelve mejor mediante tabla.
- Política de gestión: origen autorizado frente a origen bloqueado.
- Integración AD/Samba: una evidencia funcional representativa.
- Impresión IPP/CUPS segmentada.
- WiFi pública: Internet permitido y redes internas bloqueadas.
- WiFi corporativa: servicios corporativos permitidos y gestión bloqueada.
- P16: llegada del SYN a WEB01 y explicación de la limitación experimental.
- WireGuard: túnel activo y política de acceso.
- Failover/failback WAN.
- Vista final del laboratorio/reproducibilidad.

Objetivo editorial inicial: aproximadamente **12-20 figuras en el cuerpo**, sujeto a la plantilla y a la legibilidad. No es una cuota obligatoria.

## Tablas candidatas para el cuerpo principal

- Inventario resumido de componentes.
- VLAN, subred, gateway y función.
- Equipos principales e IP.
- Matriz resumida de comunicaciones.
- Correspondencia RQ ↔ hipótesis ↔ pruebas.
- Resumen consolidado P01-P19.
- Resultados por H1/H2/H3/H4.
- Limitaciones y líneas futuras, solo si mejora la lectura.

Las tablas extensas de reglas, direccionamiento completo o configuraciones se trasladarán a anexos.

## Índices que deberá generar el documento final

- Índice general.
- Índice de figuras.
- Índice de tablas.
- Relación de anexos.

Las figuras y tablas deberán usar títulos/captions automáticos y referencias cruzadas; no se numerarán manualmente.

## Tratamiento de P16

P16 se mostrará como **PARCIAL**, no como fallo oculto ni como PASS forzado. El cuerpo resumirá que se validaron WEB01/HTTPS, DNAT/PASS, llegada del SYN y aislamiento de DMZ, pero no se completó el three-way handshake desde el cliente externo simulado. El anexo conservará las evidencias técnicas. No se atribuirá una causa exacta sin captura extremo a extremo.

## Incidencias

Las incidencias con valor académico no se mezclarán indiscriminadamente con P01-P19. Se citarán en implementación/discusión cuando expliquen una decisión o aprendizaje, y sus capturas detalladas podrán permanecer en Git o en un subapartado de anexos. INC-01 e INC-10 son candidatas por su relación directa con la topología L2 y la precedencia de reglas DNS.

## Pendiente antes de maquetar

- Verificar físicamente qué ficheros de imagen están incorporados al repositorio y cuáles existen solo fuera de Git.
- Revisar resolución y legibilidad de cada captura seleccionada.
- Sanear secretos, claves privadas y datos innecesarios.
- Consolidar capítulos canónicos y retirar del flujo de maquetación versiones históricas/duplicadas sin borrarlas a ciegas.
- Ajustar la estructura y numeración a la plantilla oficial de Mundae antes de generar la versión definitiva.
