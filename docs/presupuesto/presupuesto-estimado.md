# Presupuesto estimado

## 1. Objetivo

El Ayuntamiento dispone de una partida presupuestaria orientativa máxima de **15.000 € IVA incluido** para la modernización de la infraestructura de comunicaciones de la sede.

Esta cantidad se establece como restricción económica inicial del proyecto. La selección del equipamiento se realizará teniendo en cuenta los requisitos técnicos y este límite presupuestario.

## 2. Actuaciones previstas

La partida podrá contemplar:
- sustitución de los switches existentes por cuatro switches gestionables;
- sustitución de los cuatro puntos de acceso inalámbrico;
- incorporación de un firewall basado en OPNsense;
- servidor/appliance x86 dedicado para alojar OPNsense;
- latiguillos y pequeño material;
- instalación, configuración, puesta en marcha y validación.

## 3. Infraestructura reutilizada

No se contempla inicialmente la sustitución integral de:
- cableado estructurado existente;
- armarios de comunicaciones;
- enlaces Cat 6 entre CPD y armarios de planta;
- servidor físico corporativo existente;
- servicios existentes de Active Directory, DNS y almacenamiento compartido.

El servidor físico corporativo se mantiene para sus servicios virtualizados. El firewall de producción se plantea sobre una plataforma dedicada independiente para no hacer depender el perímetro de seguridad del mismo host que aloja los servicios internos.

## 4. Estado del presupuesto

La sustitución de FortiGate 120G por OPNsense obliga a revisar el presupuesto anterior. Se elimina del presupuesto de referencia el paquete FortiGate 120G + FortiCare/UTP de 6.190,38 € y se incorpora como concepto pendiente de dimensionamiento un servidor/appliance x86 dedicado para OPNsense.

No se fija todavía un precio ni modelo para ese servidor/appliance: se cerrará cuando se determinen CPU, RAM, almacenamiento, número y velocidad de interfaces, soporte y requisitos de disponibilidad. De este modo se evita introducir una cifra no justificada.

| Concepto | Cantidad | Modelo | Precio unitario orientativo (IVA incl.) | Subtotal |
| --- | ---: | --- | ---: | ---: |
| Switch principal CPD | 1 | HPE Networking Instant On 1960 JL806A | 594,75 € | 594,75 € |
| Switch acceso planta baja, 48 puertos PoE | 1 | HPE Networking Instant On 1960 JL809A | 1.193,42 € | 1.193,42 € |
| Switch acceso planta 1, 24 puertos PoE | 1 | HPE Networking Instant On 1960 JL807A | 905,69 € | 905,69 € |
| Switch acceso planta 2, 24 puertos PoE | 1 | HPE Networking Instant On 1960 JL807A | 905,69 € | 905,69 € |
| Puntos de acceso Wi-Fi 6 | 4 | HPE Networking Instant On AP22 (R4W02A) | 120,00 € | 480,00 € |
| Servidor/appliance dedicado para OPNsense | 1 | Pendiente de dimensionar | Pendiente | Pendiente |
| OPNsense | 1 | Community Edition para laboratorio; edición/soporte de producción por valorar | Pendiente | Pendiente |
| Latiguillos Cat 6, organización y pequeño material | — | Pendiente | — | Pendiente |
| Instalación, configuración y puesta en marcha | — | — | — | Pendiente |

**Subtotal actualmente valorado, sin firewall/appliance ni servicios pendientes: 4.079,55 € IVA incluido.**

El presupuesto final deberá incorporar el servidor/appliance de OPNsense y, si se considera necesario para una implantación real, soporte o edición comercial. Incluso con el cambio de plataforma se mantiene el límite orientativo de **15.000 € IVA incluido**.

Los importes definitivos deberán justificarse mediante precios de referencia obtenidos en el momento de elaborar el presupuesto final.
