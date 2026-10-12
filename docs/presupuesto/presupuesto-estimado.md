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

## 4. Presupuesto de referencia

La sustitución de FortiGate 120G por OPNsense obliga a revisar el presupuesto anterior. Se elimina del presupuesto de referencia el paquete FortiGate 120G + FortiCare/UTP de 6.190,38 € y se incorpora como concepto pendiente de dimensionamiento un servidor/appliance x86 dedicado para OPNsense.

No se fija un precio ni modelo concreto para ese servidor/appliance porque el laboratorio no aporta una oferta comercial verificable. La memoria mantendrá este concepto como coste por dimensionar y distinguirá expresamente el coste del prototipo virtual del coste de una implantación real.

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


## 5. Criterio económico para la memoria

El presupuesto es **orientativo de implantación real**, no el coste de construcción del laboratorio. Los precios de equipamiento que se mantengan en la memoria deberán acompañarse de fuente y fecha de consulta antes de la entrega. Los conceptos no respaldados por una referencia verificable permanecerán como `por dimensionar` o se excluirán del total.

No debe presentarse el subtotal de 4.079,55 € como presupuesto final: únicamente suma los elementos actualmente valorados y excluye firewall/appliance, pequeño material, instalación y soporte.

## 6. Elementos sin coste adicional en el prototipo

El laboratorio utiliza virtualización y software disponible para fines académicos o comunitarios. Esto no implica coste cero en una implantación municipal real: hardware, soporte, mantenimiento, energía, licencias aplicables y horas de trabajo deben valorarse de forma independiente cuando corresponda.
