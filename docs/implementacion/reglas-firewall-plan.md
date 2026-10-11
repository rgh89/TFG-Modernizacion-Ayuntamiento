# Plan de reglas de firewall OPNsense

> Documento operativo. Las reglas marcadas como **CREADA** ya se configuraron durante la sesión; las marcadas **PENDIENTE** son la plantilla para continuar. Antes de cerrar el TFG se validarán mediante pruebas y logs.

## Objetos y alias
- **IMPRESORAS** — CREADO: 192.168.60.10, .11, .12, .13, .14.
- **REDES_INTERNAS** — CREADO: 192.168.10.0/24, 20.0/24, 30.0/24, 40.0/24, 50.0/24, 60.0/24, 70.0/24, 80.0/24 y 90.0/24.
- **INFORMATICA_ADMIN** — PENDIENTE: 192.168.30.10 y 192.168.30.11.
- **SRV_DC01** — opcional/recomendado: 192.168.50.10.
- **SRV_FS01** — opcional/recomendado: 192.168.50.11.

## Orden general
OPNsense procesa las reglas de arriba abajo. Las excepciones específicas deben situarse antes de los bloqueos generales. El objetivo es denegación por defecto entre VLAN y permisos explícitos.

## VLAN80 — WIFI_CORP
| # | Estado | Acción | Protocolo | Origen | Destino | Puerto | Descripción |
|---|---|---|---|---|---|---|---|
| 1 | CREADA/VALIDADA | Pass | TCP/UDP | WIFI_CORP net | 192.168.50.10 | 53 | DNS corporativo |
| 2 | CREADA/VALIDADA | Pass | TCP | WIFI_CORP net | 192.168.50.11 | 445 | SMB servidor de ficheros |
| 3 | CREADA/VALIDADA | Pass | TCP | WIFI_CORP net | IMPRESORAS | 631 | Impresión IPP/CUPS |
| 4 | CREADA/VALIDADA | Block | IPv4 any | WIFI_CORP net | REDES_INTERNAS | any | Bloquear resto de redes internas salvo excepciones explícitas |
| 5 | CREADA/VALIDADA | Pass | IPv4 any | WIFI_CORP net | any | any | Salida a Internet |

P15 validó desde `192.168.80.50` DNS corporativo, SMB/445, IPP/CUPS/631 y salida HTTPS. El acceso a SW-CPD `192.168.70.10:443` permaneció bloqueado. WEB01 `192.168.100.10:443` resultó accesible conforme a la excepción web corporativa hacia DMZ. La impresión efectiva del laboratorio usa IPP/TCP 631; RAW/9100 no se presenta como mecanismo final.

## VLAN90 — WIFI_PUBLICA
Objetivo: Internet únicamente; ningún acceso a infraestructura municipal.

| # | Estado | Acción | Protocolo | Origen | Destino | Puerto | Descripción |
|---|---|---|---|---|---|---|---|
| 1 | CREADA/VALIDADA | Pass | TCP/UDP | WIFI_PUBLICA net | WIFI_PUBLICA address | 53 | DNS mediante OPNsense; debe preceder al bloqueo general |
| 2 | CREADA/VALIDADA | Block | IPv4 any | WIFI_PUBLICA net | REDES_INTERNAS | any | Aislar red pública de redes municipales |
| 3 | CREADA/VALIDADA | Pass | IPv4 any | WIFI_PUBLICA net | any | any | Internet |

DHCP se presta mediante Kea en la propia interfaz y anuncia `192.168.90.1` como gateway/DNS. P14 detectó que el bloqueo general interceptaba inicialmente UDP/53 hacia el propio firewall; la precedencia se corrigió y DNS, HTTPS/navegación e aislamiento quedaron validados. Véase INC-10.

## VLAN30 — PLANTA_2
Contiene Urbanismo e Informática. Los dos equipos de Informática tendrán permisos de administración mediante alias INFORMATICA_ADMIN.

Plantilla prevista:
| Estado | Acción | Protocolo | Origen | Destino | Puerto | Finalidad |
|---|---|---|---|---|---|---|
| PENDIENTE | Pass | TCP/UDP | PLANTA_2 net | 192.168.50.10 | 53 | DNS corporativo |
| PENDIENTE | Pass | TCP | PLANTA_2 net | 192.168.50.11 | 445 | Ficheros |
| PENDIENTE | Pass | TCP | PLANTA_2 net | IMPRESORAS | 9100 | Impresión |
| PENDIENTE | Pass | TCP | INFORMATICA_ADMIN | GESTION net | 443,22 | Administración HTTPS/SSH |
| PENDIENTE | Pass | ICMP | INFORMATICA_ADMIN | GESTION net | — | Diagnóstico autorizado |
| PENDIENTE | Block | IPv4 any | PLANTA_2 net | REDES_INTERNAS | any | Bloquear accesos internos no autorizados |
| PENDIENTE | Pass | IPv4 any | PLANTA_2 net | any | any | Internet |

La regla temporal ICMP PLANTA_2 -> This Firewall se eliminará cuando las pruebas definitivas estén preparadas.

## VLAN10 — PLANTA_BAJA
Plantilla: DNS corporativo -> DC01; SMB -> FS01; impresión -> IMPRESORAS; bloquear REDES_INTERNAS; permitir Internet.

## VLAN20 — PLANTA_1
Plantilla: DNS corporativo -> DC01; SMB -> FS01; impresión -> IMPRESORAS; bloquear REDES_INTERNAS; permitir Internet.

## VLAN40 — POLICIA
Plantilla: DNS corporativo -> DC01; SMB -> FS01; impresión -> IMPRESORAS; bloquear acceso a VLAN de plantas y GESTION salvo necesidad documentada; permitir Internet.

## VLAN50 — SERVIDORES
No crear una regla general SERVIDORES -> REDES_INTERNAS. Permitir únicamente tráfico iniciado por servidores cuando exista necesidad técnica documentada (actualizaciones, DNS/NTP u otros servicios concretos). El tráfico de respuesta a conexiones permitidas se gestiona por el carácter stateful del firewall.

## VLAN60 — IMPRESORAS
No permitir que las impresoras inicien conexiones hacia VLAN de usuarios o GESTION salvo necesidad técnica concreta. Los clientes autorizados iniciarán la impresión hacia esta VLAN.

## VLAN70 — GESTION
Reservada a gestión de switches/AP/firewall. El acceso de administración desde VLAN30 se limita a INFORMATICA_ADMIN. Mantener la regla ICMP temporal solo durante el montaje y sustituirla al validar la política final.

## Reglas auxiliares del laboratorio
La interfaz LAN/VMnet1 es una red OOB temporal. Sus reglas por defecto se conservan mientras sean necesarias para no perder acceso de administración. No se contabilizan como política municipal definitiva.

## Criterios antes de dar una interfaz por cerrada
- Confirmar direccionamiento y gateway.
- Confirmar tabla MAC/ARP cuando proceda.
- Probar cada permiso esperado.
- Probar al menos un bloqueo esperado.
- Comprobar Internet cuando corresponda.
- Revisar logs de firewall.
- Asociar la prueba a P01-P19.
- Eliminar reglas TEMP que ya no sean necesarias.
