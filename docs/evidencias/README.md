# Evidencias del laboratorio

Este directorio reúne una selección de evidencias técnicas obtenidas durante la implementación y validación del TFG.

El objetivo no es almacenar capturas de cada paso, sino conservar aquellas que permitan demostrar de forma clara y reproducible la configuración del entorno, la implementación de la arquitectura y los resultados de las pruebas.

## Estructura

- `01_entorno/`: plataforma de virtualización, versiones y preparación del laboratorio.
- `02_switching/`: AOS-CX, VLAN, puertos de acceso, trunks 802.1Q y, en su caso, agregación de enlaces.
- `03_fortigate/`: interfaces, subinterfaces VLAN, routing, políticas, NAT, DHCP y registros relevantes.
- `04_servidores/`: servicios auxiliares reproducidos en laboratorio (AD/DNS, SMB y otros estrictamente necesarios).
- `05_pruebas/`: evidencias de las pruebas de validación y resultados observados.

## Criterios

Cada evidencia incorporada deberá:
1. demostrar un aspecto técnico relevante;
2. evitar contraseñas, licencias, claves u otra información sensible;
3. relacionarse, cuando proceda, con una prueba o requisito del proyecto;
4. conservar un nombre descriptivo y un identificador EV-XX;
5. evitar duplicados o capturas meramente procedimentales.

## Registro de evidencias

| ID | Fecha | Bloque | Evidencia | Qué demuestra | Prueba relacionada |
|---|---|---|---|---|---|
| EV-01 | 24/09/2026 | Entorno | Pendiente de selección | Despliegue del entorno de virtualización | Preparación |
| EV-02 | 24/09/2026 | Switching | Pendiente de selección | Arranque y versión del simulador AOS-CX | Preparación |
| EV-03 | Pendiente | Switching | Pendiente | Trunk 802.1Q FortiGate–SW-CPD | P03 |

> El registro se actualizará progresivamente conforme se ejecuten las configuraciones y pruebas. Las imágenes originales se conservarán localmente y al repositorio se incorporará únicamente una selección representativa.
