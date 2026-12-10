# Modernización tecnológica de un Ayuntamiento — TFG de Ingeniería Informática

> **Para el director del TFG:** [Guía de revisión para Javier Plitt-Stevens](docs/GUIA-PARA-EL-TUTOR.md). Incluye los accesos directos a la arquitectura, la matriz de pruebas, los resultados, las evidencias disponibles y las limitaciones. La memoria oficial se comparte por separado mediante el canal académico.

Repositorio del Trabajo Fin de Grado de Ingeniería Informática, **tipología B — Investigación aplicada**. La memoria Word/PDF oficial se facilita al tutor y al tribunal por el canal académico. Los documentos de `docs/memoria/` son borradores y materiales históricos, no una copia actualizada del PDF entregable.

El proyecto diseña, implementa y valida experimentalmente una arquitectura de red segmentada para un escenario representativo de un ayuntamiento de pequeño tamaño, sin mediciones en una red municipal real. El laboratorio reproduce los elementos necesarios para comprobar VLAN, trunks 802.1Q, routing inter-VLAN, política de firewall, servicios corporativos, Wi-Fi, DMZ, acceso remoto y continuidad básica de Internet.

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

Las pruebas y su trazabilidad se encuentran en [resultados.csv](docs/pruebas/resultados.csv), la [documentación de pruebas](docs/pruebas/README.md), el [registro de evidencias](docs/evidencias/registro-evidencias.md) y la [guía de reconstrucción](docs/implementacion/GUIA-REPRODUCCION-LABORATORIO.md). El [manifiesto de origen de evidencias](docs/evidencias/MANIFIESTO-ORIGEN-2026.md) identifica 23 capturas seleccionadas con nombres, tamaños y huellas SHA-256 cotejables con el ZIP original. Las capturas y exportaciones sensibles no se alojan en GitHub. El [paquete de evidencias seleccionado](docs/evidencias/MANIFIESTO-ORIGEN-2026.md) debe facilitarse por un canal privado al tribunal cuando proceda.

La coherencia documental de los 19 resultados se comprueba ejecutando `python scripts/validar_campana.py`. Para inventariar el ZIP privado sin extraer secretos: `python scripts/inventariar_zip_evidencias.py /ruta/Informe.zip --salida inventario.csv`. Véase [guía de scripts](scripts/README.md). Estos scripts no sustituyen la revisión de evidencias.

## Alcance

El objeto principal es la red y su política de comunicaciones. AD/DNS, Samba, Apache, WireGuard y otros servicios se utilizan como elementos representativos para validar la arquitectura.

Quedan fuera del alcance principal una adecuación completa al ENS, MAGERIT, SIEM, IDS/IPS y hardening avanzado. Estas materias se reservan para una posible continuidad en el TFG de Ciberseguridad.

## Organización

- `docs/arquitectura/`: diseño, direccionamiento, VLAN y matriz de comunicaciones.
- `docs/implementacion/`: construcción y estado técnico del laboratorio.
- `docs/pruebas/`: campaña experimental y dataset de resultados.
- `docs/evidencias/`: registro, plan y [criterios de cierre/custodia](docs/evidencias/CIERRE-EVIDENCIAS-2026-10-19.md).
- `docs/defensa/`: [guía de presentación, tiempos, evidencias y preguntas del tribunal](docs/defensa/README.md).
- `scripts/`: [validación del CSV e inventariado de evidencias](scripts/README.md).
- `docs/memoria/`: documentos de trabajo e histórico modular; [matriz de correspondencia con las ilustraciones del PDF](docs/memoria/MATRIZ-MAESTRA-MAQUETACION-EVIDENCIAS.md). **No sustituye al Word/PDF entregable ni está sincronizado automáticamente con él.**
- `docs/ciberseguridad/`: material reservado para la continuidad del proyecto.
- `docs/referencias/`: fuentes realmente consultadas.
- `configs/`: documentación de interfaces y criterios para generar configuraciones saneadas. No se distribuyen exportaciones completas ni secretos.

No se almacenan contraseñas, claves privadas, PSK, archivos XML de configuración completos, ISO, OVA ni discos de máquinas virtuales. Los hashes de administración capturados en algunas evidencias P19 permanecen fuera de Git hasta su saneamiento.

## Licencia y distribución

Los materiales técnicos propios del repositorio se ofrecen bajo [licencia MIT](LICENSE) con las exclusiones y condiciones indicadas en [LICENSING.md](LICENSING.md). **MIT permite también la reutilización comercial**, por lo que su alcance debe ser conocido por el autor. No incluye credenciales, sistemas de terceros, copias de seguridad originales, capturas sensibles ni la memoria académica entregada separadamente.

## Estado de entrega

- **Campaña de pruebas:** cerrada (18 PASS, P16 PARCIAL); CSV y documentación disponibles.
- **Documentación, trazabilidad y comprobaciones:** preparadas; las capturas originales se custodian fuera del repositorio.
- **Pendiente administrativo:** facilitar el PDF definitivo y la selección de evidencias al tribunal por un canal apropiado, y conceder acceso al repositorio privado **como mínimo 48 horas antes de la defensa**.
- **Revisión técnica:** las pruebas negativas de TCP no permiten atribuir causalidad a una regla sin registros; no se debe declarar restauración completa ni publicación HTTPS exterior demostrada.
