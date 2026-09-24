# Evidencias del laboratorio

Este directorio reúne una selección de evidencias técnicas obtenidas durante la implementación y validación del TFG.

El objetivo no es almacenar capturas de cada paso, sino conservar aquellas que permitan demostrar de forma clara la preparación del entorno, la implementación de la arquitectura y los resultados de las pruebas.

## Estructura

- `01_entorno/`: plataforma de virtualización, software utilizado y preparación del laboratorio.
- `02_switching/`: AOS-CX, VLAN, puertos de acceso y trunks 802.1Q.
- `03_fortigate/`: interfaces, subinterfaces VLAN, routing, políticas, NAT, DHCP y registros relevantes.
- `04_servidores/`: servicios auxiliares reproducidos en laboratorio.
- `05_pruebas/`: evidencias de las pruebas de validación y resultados observados.

## Índice de evidencias

| ID | Fecha | Carpeta | Nombre de archivo | Descripción / qué acredita | Estado |
|---|---|---|---|---|---|
| EV-01 | 24/09/2026 | 01_entorno | `EV-01_vmware_workstation_version.jpg` | VMware Workstation Pro 26H1 (26.0.0.25388281), Windows 11 Pro y recursos del equipo anfitrión utilizados para el laboratorio. | Pendiente de subir |
| EV-02 | 24/09/2026 | 01_entorno | `EV-02_packet_tracer_version.jpg` | Instalación de Cisco Packet Tracer 9.0.1 como herramienta auxiliar de diseño/simulación. | Pendiente de subir |
| EV-03 | 24/09/2026 | 01_entorno | `EV-03_vmware_redes_virtuales.png` | Configuración de las redes virtuales de VMware: VMnet1 Host-only y VMnet8 NAT en 172.16.250.0/24. | Pendiente de subir |
| EV-04 | 24/09/2026 | 01_entorno | `EV-04_fortigate_adaptadores_vmware.png` | Despliegue de la máquina virtual FortiGate y preparación de sus adaptadores de red en VMware. | Pendiente de subir |
| EV-05 | 24/09/2026 | 01_entorno | `EV-05_segmento_TFG-TRUNK.png` | Creación del segmento LAN `TFG-TRUNK`, destinado a transportar el enlace troncal virtual entre FortiGate y SW-CPD. | Pendiente de subir |
| EV-06 | 24/09/2026 | 02_switching | `EV-06_sw-cpd_aoscx_vmware.png` | Despliegue de la máquina virtual `SW-CPD` basada en AOS-CX Switch Simulator y asignación inicial de recursos/adaptadores. | Pendiente de subir |
| EV-07 | 24/09/2026 | 02_switching | `EV-07_aoscx_primer_arranque.png` | Primer arranque correcto del simulador AOS-CX y disponibilidad de la consola del switch virtual. | Pendiente de subir |
| EV-08 | 24/09/2026 | 02_switching | `EV-08_aoscx_version.png` | Verificación mediante `show version` de AOS-CX Virtual 10.18.0001. | Pendiente de subir |

## Ubicación prevista

```text
docs/evidencias/
├── README.md
├── 01_entorno/
│   ├── EV-01_vmware_workstation_version.jpg
│   ├── EV-02_packet_tracer_version.jpg
│   ├── EV-03_vmware_redes_virtuales.png
│   ├── EV-04_fortigate_adaptadores_vmware.png
│   └── EV-05_segmento_TFG-TRUNK.png
├── 02_switching/
│   ├── EV-06_sw-cpd_aoscx_vmware.png
│   ├── EV-07_aoscx_primer_arranque.png
│   └── EV-08_aoscx_version.png
├── 03_fortigate/
├── 04_servidores/
└── 05_pruebas/
```

## Criterios de selección

Las evidencias incorporadas al repositorio deben demostrar un aspecto técnico relevante y evitar información sensible. No se incluirán contraseñas, claves, licencias, imágenes de máquinas virtuales, ISO, OVA, discos virtuales ni capturas redundantes.

Las capturas originales pueden conservarse localmente. En GitHub se mantendrá únicamente una selección representativa y se actualizará este índice conforme avance la implementación y la batería de pruebas.

> Los identificadores EV-XX se mantendrán durante el resto del proyecto para poder referenciar las mismas evidencias desde la memoria, los anexos y la documentación de las pruebas.
