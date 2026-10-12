# Presupuesto estimado de implantación municipal

**Fecha de consulta de precios:** 12/10/2026. **Naturaleza:** estimación académica, no oferta comercial ni presupuesto adjudicable. **Límite de referencia:** 15.000 € IVA incluido.

## 1. Alcance

Se presupuesta una implantación hipotética en un ayuntamiento pequeño, con cuatro switches gestionables, cuatro puntos de acceso Wi-Fi 6 y firewall OPNsense en appliance dedicado. Se reutilizan cableado estructurado, armarios, servidor corporativo, AD/DNS y almacenamiento existentes. No se presupuesta la adquisición de los equipos virtuales del laboratorio.

La plataforma de pruebas utiliza Aruba AOS-CX virtual; los equipos físicos propuestos son **HPE Instant On 1960**, una familia distinta. Se considera una equivalencia funcional orientativa (VLAN/trunks/PoE), no una identidad de firmware ni garantía de reproducción literal de comandos AOS-CX.

## 2. Equipamiento: referencias web y estimaciones

| Concepto | Cant. | Referencia | Precio unitario con IVA (€) | Subtotal (€) | Tipo |
|---|---:|---|---:|---:|---|
| Switch CPD 24G | 1 | HPE Instant On 1960 JL806A | 594,75 | 594,75 | Precio web de referencia |
| Switch PBJ 48G PoE | 1 | HPE Instant On 1960 JL809A | 1.193,42 | 1.193,42 | Precio histórico de referencia; contrastar al comprar |
| Switch P1 24G PoE | 1 | HPE Instant On 1960 JL807A | 905,69 | 905,69 | Precio web de referencia |
| Switch P2 24G PoE | 1 | HPE Instant On 1960 JL807A | 905,69 | 905,69 | Precio web de referencia |
| Puntos de acceso Wi-Fi 6 | 4 | HPE Instant On AP22 R4W02A | 120,00 | 480,00 | Precio web de referencia |
| Appliance firewall | 1 | OPNsense DEC740 | 1.183,38 | 1.183,38 | **Estimación**: web 978,00 € + 21 % IVA supuesto |
| Latiguillos Cat 6 1 m | 20 | PcCom Essential CU AWG24 | 2,49 | 49,80 | Precio web de referencia |
| Organización, etiquetas y consumibles | 1 | Material diverso | 250,00 | 250,00 | Estimación |
| Instalación, configuración y pruebas | 40 h | 60 €/h, IVA incluido | 60,00 | 2.400,00 | Estimación académica |
| Reserva para imprevistos | 1 | Importe global | 500,00 | 500,00 | Estimación |

**Total estimado: 8.462,73 € IVA incluido.**

**Margen respecto al límite de 15.000 €: 6.537,27 €.**

Los 978,00 € del DEC740 proceden de la tienda oficial OPNsense. La estimación aplica el IVA español del 21 % como hipótesis conservadora; debe comprobarse si el precio publicado ya incorpora impuestos y añadir, si corresponde, portes. Los importes de mano de obra y consumibles son **supuestos de cálculo**, no tarifas verificadas en una oferta.

## 3. Fuentes de precios consultadas

- JL806A (594,75 €): https://www.pccomponentes.com/conmutador-hpe-instant-on-1960-24-puertos-gigabit-2-sfp-plus-gestionado-l2-plus
- JL807A (905,69 €): https://www.pccomponentes.com/conmutador-hpe-instant-on-1960-24-puertos-gigabit-poe-370w-10g
- AP22 R4W02A (120,00 €): https://www.pccomponentes.com/hpe-instant-on-ap22-punto-de-acceso
- JL809A: precio de referencia previo 1.193,42 €; contraste de mercado: https://www.idealo.es/precios/202039067/hpe-aruba-instant-on-1960-48g-40p-class4-8p-class6-poe-2xgt-2sfp-600w-jl809a.html
- OPNsense DEC740 (978,00 € publicado): https://shop.opnsense.com/product/dec740-opnsense-desktop-security-appliance/
- Latiguillo Cat6 CU 1 m (2,49 €): https://www.pccomponentes.com/pccom-essential-cable-de-red-rj45-cat6-utp-cu-awg24-hasta-1000mbps-1m-gris

Los precios pueden variar según disponibilidad, proveedor, gastos de envío y régimen fiscal.

## 4. Supuestos, límites y exclusiones

- No se incluyen sustitución del cableado estructurado, obra civil, racks nuevos, SAI, renovación del servidor ni NAS.
- No se incluye soporte profesional anual OPNsense, mantenimiento plurianual ni redundancia de firewall. Deben presupuestarse aparte si se exigen en una contratación real.
- El modelo DEC740 se usa como referencia económica, **no como dimensionamiento validado**. Antes de comprar habría que contrastar caudal con inspección, número de usuarios, VPN, enlaces, disponibilidad y soporte.
- La estimación de 40 horas se usa únicamente para completar el ejercicio presupuestario y debe sustituirse por una planificación detallada para una implantación real.
- La reserva de 500 € no reemplaza un análisis de riesgos económico.
- El presupuesto muestra que la solución planteada puede ser económicamente plausible bajo los supuestos expuestos; **no acredita que una contratación real vaya a costar exactamente esa cifra**.

## 5. Tratamiento en la memoria

Este documento es la fuente canónica del presupuesto del TFG. La memoria debe citar los importes como **estimación de implantación**, distinguir precios observados de hipótesis de cálculo y no presentar el laboratorio virtual como una instalación municipal real.
