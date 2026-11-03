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

La campaña experimental P01-P19 está cerrada: **P01-P15 PASS, P16 PARCIAL y P17-P19 PASS**. P16 conserva como limitación experimental que **no se demostró la publicación HTTPS de extremo a extremo** ni se determinó su causa; no se presenta como PASS. P18 prueba *failover/failback* funcional, sin tiempos medidos ni alta disponibilidad integral. P19 documenta inventario, persistencia y copias de configuración, pero **no** una restauración completa desde cero. P12 y P15 se describen con el alcance exacto de las comprobaciones de conectividad realizadas.

Las pruebas y su trazabilidad se encuentran en [resultados.csv](docs/pruebas/resultados.csv), la [documentación de pruebas](docs/pruebas/README.md), el [registro de evidencias](docs/evidencias/registro-evidencias.md) y la [guía de reconstrucción](docs/implementacion/GUIA-REPRODUCCION-LABORATORIO.md). Las capturas originales y exportaciones sensibles pueden estar únicamente bajo custodia privada: no se presupone que todas estén alojadas en Git.

## Alcance

El objeto principal es la red y su política de comunicaciones. AD/DNS, Samba, Apache, WireGuard y otros servicios se utilizan como elementos representativos para validar la arquitectura.

Quedan fuera del alcance principal una adecuación completa al ENS, MAGERIT, SIEM, IDS/IPS y hardening avanzado. Estas materias se reservan para una posible continuidad en el TFG de Ciberseguridad.

## Organización

- `docs/arquitectura/`: diseño, direccionamiento, VLAN y matriz de comunicaciones.
- `docs/implementacion/`: construcción y estado técnico del laboratorio.
- `docs/pruebas/`: campaña experimental y dataset de resultados.
- `docs/evidencias/`: registro, plan y [criterios de cierre/custodia](docs/evidencias/CIERRE-EVIDENCIAS-2026-10-19.md).
- `docs/defensa/`: [guía de presentación, tiempos, evidencias y preguntas del tribunal](docs/defensa/README.md).\n- `docs/memoria/`: documentos de trabajo e histórico modular; [matriz de correspondencia con las ilustraciones del PDF](docs/memoria/MATRIZ-MAESTRA-MAQUETACION-EVIDENCIAS.md). **No sustituye al Word/PDF entregable ni está sincronizado automáticamente con él.**
- `docs/ciberseguridad/`: material reservado para la continuidad del proyecto.
- `docs/referencias/`: fuentes realmente consultadas.
- `configs/`: configuraciones saneadas cuando se incorporen.

No se almacenan contraseñas, claves privadas, PSK, archivos XML de configuración completos, ISO, OVA ni discos de máquinas virtuales. Los hashes de administración capturados en algunas evidencias P19 permanecen fuera de Git hasta su saneamiento.

## Licencia y distribución

**Pendiente de decisión del autor:** todavía no existe un archivo `LICENSE` que conceda permisos de reutilización de este proyecto. No debe darse por aplicada MIT, Apache-2.0 ni otra licencia de manera implícita. Antes del depósito definitivo, elegir una licencia reconocida compatible con la normativa académica y aplicarla solo a los contenidos cuyos derechos puedan licenciarse; las capturas y archivos sensibles no deben hacerse públicos.
