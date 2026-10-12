# Fuentes y recursos técnicos

Este documento reúne las fuentes oficiales utilizadas durante la preparación, implementación y validación del laboratorio del TFG. Su finalidad es mantener la trazabilidad de las descargas, documentación técnica y consultas realizadas, y facilitar posteriormente la elaboración de la bibliografía y webgrafía de la memoria.

> Se priorizan fuentes oficiales de fabricantes y documentación primaria. La inclusión de una URL en este registro no implica que deba aparecer necesariamente en la bibliografía final.

## Software y plataformas utilizadas

| ID | Recurso | Fabricante / entidad | Finalidad en el TFG | Fuente oficial |
|---|---|---|---|---|
| F-01 | VMware Workstation Pro | Broadcom / VMware | Plataforma de virtualización utilizada para construir el laboratorio. | https://support.broadcom.com/ |
| F-02 | Cisco Packet Tracer | Cisco Networking Academy | Herramienta evaluada como apoyo de representación; no constituye evidencia de la campaña P01-P19. | https://www.netacad.com/ |
| F-03 | AOS-CX Switch Simulator | HPE Networking | Simulación del switching gestionable y validación de VLAN y enlaces 802.1Q. | https://networkingsupport.hpe.com/ |
| F-04 | OPNsense Community Edition | Deciso / OPNsense | Firewall virtual del laboratorio para interfaces VLAN, routing inter-VLAN, NAT, DHCP, políticas y logging. | https://opnsense.org/ |
| F-05 | OPNsense Download | Deciso / OPNsense | Descarga oficial de la imagen de instalación utilizada en el laboratorio. Para VMware se empleará arquitectura amd64 e imagen DVD/ISO. | https://opnsense.org/download/ |
| F-06 | Windows | Microsoft | Sistema operativo de clientes y Windows Server para servicios auxiliares del laboratorio. | https://www.microsoft.com/ |
| F-07 | Debian | Debian Project | Servidor Linux utilizado para servicios auxiliares, principalmente SMB/Samba. | https://www.debian.org/ |
| F-08 | Wireshark | Wireshark Foundation | Herramienta auxiliar considerada para diagnóstico; no debe citarse como instrumento de una prueba salvo que exista evidencia de su uso. | https://www.wireshark.org/ |
| F-09 | FortiGate / FortiOS | Fortinet | Plataforma inicialmente evaluada para el firewall virtual. Se conserva como antecedente de la decisión de diseño, pero no será la plataforma principal del laboratorio. | https://docs.fortinet.com/ |

## Documentación técnica HPE / AOS-CX

| ID | Documento / recurso | Uso previsto |
|---|---|---|
| F-10 | HPE Networking Support | Portal de soporte y documentación oficial de switching. |
| F-11 | AOS-CX 10.18 Documentation / CLI Reference | Consulta de comandos de VLAN, puertos access, trunks y verificación de configuración. |
| F-12 | AOS-CX 10.18 OVA Release Notes | Identificación de capacidades y limitaciones del simulador utilizado en el laboratorio. |

Fuentes:
- https://www.hpe.com/es/es/support/networking.html
- https://support.hpe.com/
- https://networkingsupport.hpe.com/

## Documentación técnica OPNsense

OPNsense sustituye a FortiGate-VM como plataforma principal del firewall virtual del laboratorio. Se utilizará para reproducir las interfaces VLAN, el routing inter-VLAN, las reglas derivadas de la matriz de comunicaciones, NAT, DHCP de las redes inalámbricas y logging.

Fuentes principales:
- https://opnsense.org/
- https://opnsense.org/download/
- https://docs.opnsense.org/

## Antecedente FortiGate-VM

Durante la fase inicial se desplegó FortiGate-VM con FortiOS 7.6.7. La licencia de evaluación disponible introducía restricciones que condicionaban la reproducción completa de la matriz de políticas del proyecto. Por este motivo se decidió mantener FortiGate como antecedente técnico y continuar la validación funcional con OPNsense. La incidencia y la decisión deberán documentarse sin ocultar el cambio de plataforma.

## Criterio para incorporar nuevas fuentes

Cuando durante el desarrollo sea necesario consultar documentación técnica se registrará preferentemente:

1. documentación oficial del fabricante;
2. versión del producto a la que corresponde;
3. funcionalidad para la que se ha utilizado;
4. fecha de consulta cuando se traslade a la bibliografía final;
5. documentación secundaria únicamente cuando aporte información no disponible en una fuente primaria.

## Uso posterior en la memoria

Este archivo funciona como registro de trabajo. Antes de entregar la memoria se revisarán las fuentes realmente utilizadas y se convertirán las referencias necesarias al formato bibliográfico exigido por la universidad, evitando incluir páginas que únicamente se hayan utilizado para realizar una descarga.

## Historial

- **24/09/2026:** creación del registro a partir de las fuentes utilizadas durante la preparación inicial del laboratorio.
- **27/09/2026:** incorporación de OPNsense como firewall principal del laboratorio y conservación de FortiGate-VM como antecedente de la decisión de diseño.


## Fuentes que deben incorporarse al redactar la memoria

El registro técnico todavía no equivale a la bibliografía académica final. Durante la redacción deberán incorporarse, únicamente cuando se utilicen en el texto, fuentes primarias para:

- IEEE 802.1Q y conceptos de VLAN/trunk, usando documentación normativa o del fabricante;
- Active Directory y DNS en Windows Server;
- Samba e integración con Active Directory;
- WireGuard;
- DHCP/Kea utilizado por OPNsense;
- NAT, filtrado stateful y multi-WAN de OPNsense;
- CUPS/IPP cuando se describa la validación de impresión;
- metodología experimental y reproducibilidad, si el marco académico lo requiere.

No se añadirán referencias para “rellenar” la bibliografía. Cada entrada final deberá poder vincularse a una afirmación concreta de la memoria.

## Separación de fuentes de producto y bibliografía

Los enlaces de descarga o soporte utilizados para construir el laboratorio pueden permanecer en este registro aunque no se citen en la memoria. `docs/memoria/11-referencias.md` contendrá únicamente las referencias efectivamente citadas en el documento académico.
