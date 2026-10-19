# Matriz maestra de maquetación y evidencias

> Documento de trabajo para convertir las evidencias técnicas P01-P19 en una memoria académica legible, trazable y sin capturas redundantes.

## Criterio editorial

Las evidencias se distribuyen en tres niveles:

1. **Cuerpo de la memoria:** solo figuras que ayudan a comprender la arquitectura, una decisión de diseño o un resultado especialmente relevante.
2. **Anexo A — Evidencias de la campaña experimental:** selección suficiente para demostrar P01-P19 sin trasladar al cuerpo todas las capturas.
3. **Archivo externo / repositorio:** el conjunto original de evidencias puede conservarse externamente; Git mantiene la trazabilidad, resultados y documentación necesaria. No es obligatorio versionar todas las capturas.

No se fuerza una captura por cada comprobación. Se priorizan legibilidad, trazabilidad y correspondencia con los resultados realmente demostrados.

## Estructura final de anexos

- **Anexo A. Evidencias de la campaña experimental:** P01-P19.
- **Anexo B. Configuración del entorno experimental.**
- **Anexo C. Matriz de comunicaciones y direccionamiento.**
- **Anexo D. Reproducibilidad del entorno experimental.**

## Matriz P01-P19

| Prueba | Resultado | Criterio final de evidencia | Relación principal |
|---|---|---|---|
| P01 | PASS | Topología, acceso a OPNsense e inventario VMware | soporte |
| P02 | PASS | VLAN en SW-CPD | RQ1/H1 |
| P03 | PASS | trunk OPNsense-SW-CPD | RQ1/H1 |
| P04 | PASS | trunks de los tres switches de planta | RQ1/H1 |
| P05 | PASS | gestión autorizada y bloqueos desde usuarios | RQ1/H1, RQ2/H2 |
| P06 | PASS | DHCP corporativo, público y leases | RQ3/H3 |
| P07 | PASS | DNS y localización del DC | RQ2/H2 |
| P08 | PASS | unión al dominio e identidades AD | RQ2/H2 |
| P09 | PASS | Samba autorizado | RQ2/H2 |
| P10 | PASS | Samba denegado | RQ2/H2 |
| P11 | PASS | SSH administrativo autorizado | RQ2/H2 |
| P12 | PASS | default-deny y registro de bloqueo | RQ2/H2 |
| P13 | PASS | CUPS, IPP y trabajo procesado | RQ2/H2 |
| P14 | PASS | WiFi pública: Internet permitido e internos/DMZ bloqueados | RQ3/H3 |
| P15 | PASS | WiFi corporativa: servicios permitidos, gestión bloqueada y DMZ permitida | RQ3/H3 |
| P16 | PARCIAL | WEB01 local + aislamiento DMZ + identidad del cliente WAN simulado | RQ2/H2 |
| P17 | PASS | WireGuard, SMB permitido, bloqueos, Internet y política | RQ2/H2 |
| P18 | PASS | secuencia normal → failover → backup → failback | RQ4/H4 |
| P19 | PASS | inventario, redes/interfaces/VLAN, versión y backup OPNsense; persistencia documentada | soporte |

## Selección final del Anexo A

- P01: A.1-A.3.
- P02: A.4.
- P03: A.5.
- P04: A.6-A.8.
- P05: A.9-A.12.
- P06: A.13-A.15.
- P07: A.16-A.17.
- P08: A.18-A.19.
- P09: A.20.
- P10: A.21.
- P11: A.22.
- P12: A.23-A.24.
- P13: A.25-A.27.
- P14: A.28-A.32.
- P15: A.33-A.36.
- P16: A.37-A.39.
- P17: A.40-A.45.
- P18: A.46-A.52.
- P19: A.53 para el backup de OPNsense. Solo se añadirá una evidencia adicional si existe realmente y se incorpora a la versión final.

## Tratamiento de P16

P16 se mantiene como **PARCIAL**. La selección final acredita el funcionamiento local de HTTP/HTTPS en SRV-WEB01, el aislamiento de la DMZ respecto a los recursos internos evaluados y la identidad del cliente WAN simulado. Se configuró DNAT TCP/443 hacia SRV-WEB01, pero la publicación HTTPS no pudo demostrarse de extremo a extremo.

No se utiliza como evidencia final una captura de `SYN-RECV` ni se afirma que el conjunto visual demuestre el procesamiento completo de DNAT.

## Tratamiento de P18

P18 se mantiene como **PASS** para RQ4/H4. Se documentó la secuencia WAN principal → caída controlada → WAN_BACKUP → recuperación → failback automático. DNS y HTTPS permanecieron operativos durante la validación. No se documentaron de forma reproducible tiempos de conmutación, recuperación o pérdida de paquetes, por lo que no se presenta como una prueba completa de alta disponibilidad.

## Tratamiento de P19

P19 se mantiene como **PASS** y tiene función metodológica. Las configuraciones de los switches se guardaron mediante las opciones de persistencia disponibles en su interfaz de administración. No existen capturas finales de `write memory`; por tanto, no deben citarse como evidencia.

El backup XML completo de OPNsense se conserva fuera de Git si contiene secretos. Solo una versión saneada sería apta para versionado.

## Conservación de evidencias y máquinas virtuales

Las máquinas virtuales originales pueden conservarse en almacenamiento externo privado y no deben subirse a Git. Las evidencias originales también pueden mantenerse en almacenamiento externo; para Git es suficiente conservar documentación, resultados, índices de evidencias y, si se desea, una selección saneada de capturas.

Antes de publicar o compartir cualquier artefacto debe comprobarse que no contenga contraseñas, claves WireGuard, PSK, hashes sensibles, licencias u otros secretos.
