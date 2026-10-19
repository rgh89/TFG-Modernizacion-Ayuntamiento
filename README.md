# TFG - Diseño e implementación de una red segmentada y segura para un entorno municipal

Repositorio de trabajo del Trabajo Fin de Grado de Ingeniería Informática, planteado como **TFG Tipo B — Investigación aplicada**.

El proyecto diseña, implementa y valida experimentalmente una arquitectura de red segmentada para un ayuntamiento ficticio de pequeño tamaño. El laboratorio reproduce los elementos necesarios para comprobar VLAN, trunks 802.1Q, routing inter-VLAN, política de firewall, servicios corporativos, Wi-Fi, DMZ, acceso remoto y continuidad básica de Internet.

## Solución implementada

- OPNsense como gateway, firewall inter-VLAN y punto de control.
- AOS-CX Switch Simulator para SW-CPD, SW-PBJ, SW-P1 y SW-P2.
- VLAN 10, 20, 30, 40, 50, 60, 70, 80, 90 y 100.
- VLAN70 para gestión de infraestructura.
- VLAN80 WIFI_CORP y VLAN90 WIFI_PUBLICA con DHCP.
- VLAN100 DMZ con SRV-WEB01.
- SRV-DC01 con Windows Server 2022, AD DS y DNS.
- SRV-FS01 con Debian/Samba integrado con Active Directory.
- WireGuard para acceso remoto con política de mínimo privilegio.
- Doble WAN con failover/failback.
- Política inter-VLAN basada en denegación por defecto y excepciones justificadas.

FortiGate-VM fue evaluado inicialmente, pero se descartó para la validación principal por las limitaciones encontradas en la licencia de evaluación. Se conserva únicamente como antecedente técnico.

## Validación

La campaña experimental P01-P19 está cerrada: **P01-P15 PASS, P16 PARCIAL y P17-P19 PASS**. P16 conserva como limitación experimental la imposibilidad de completar el handshake externo de la publicación DMZ en la topología WAN simulada, sin convertir esa limitación en un resultado positivo. Las pruebas y evidencias finales se mantienen en `docs/pruebas/` y `docs/evidencias/`.

## Alcance

El objeto principal es la red y su política de comunicaciones. AD/DNS, Samba, Apache, WireGuard y otros servicios se utilizan como elementos representativos para validar la arquitectura.

Quedan fuera del alcance principal una adecuación completa al ENS, MAGERIT, SIEM, IDS/IPS y hardening avanzado. Estas materias se reservan para una posible continuidad en el TFG de Ciberseguridad.

## Organización

- `docs/arquitectura/`: diseño, direccionamiento, VLAN y matriz de comunicaciones.
- `docs/implementacion/`: construcción y estado técnico del laboratorio.
- `docs/pruebas/`: campaña experimental y dataset de resultados.
- `docs/evidencias/`: registro, plan y [criterios de cierre/custodia](docs/evidencias/CIERRE-EVIDENCIAS-2026-10-19.md).
- `docs/memoria/`: borrador vivo de la memoria académica.
- `docs/ciberseguridad/`: material reservado para la continuidad del proyecto.
- `docs/referencias/`: fuentes realmente consultadas.
- `configs/`: configuraciones saneadas cuando se incorporen.

No se almacenan contraseñas, claves privadas, PSK, licencias, ISO, OVA ni discos de máquinas virtuales.
