# Cronograma del proyecto

Este documento recoge la planificación temporal del TFG y su evolución desde la preparación del anteproyecto hasta la fase de implementación y validación. Las fechas intermedias representan hitos de trabajo y seguimiento del proyecto.

## Septiembre de 2026

| Fecha / periodo | Actividad | Estado |
|---|---|---|
| 01/09–04/09 | Definición inicial de la idea del TFG: modernización tecnológica de un entorno municipal. Identificación preliminar de necesidades de red, sistemas y seguridad. | Finalizado |
| 05/09–08/09 | Delimitación del escenario municipal y preparación de la propuesta inicial. Revisión del alcance previsto y de los principales componentes tecnológicos. | Finalizado |
| 09/09–11/09 | Desarrollo del anteproyecto: objetivos, justificación, metodología inicial y planteamiento de la infraestructura. | Finalizado |
| 12/09–15/09 | Revisión del anteproyecto, ajustes de alcance y preparación de la versión remitida para valoración. | Finalizado |
| **16/09** | **Aceptación del anteproyecto y comienzo de la fase de desarrollo del TFG.** | **Hito completado** |
| 17/09 | Revisión detallada del alcance tras la aceptación. Orientación del proyecto hacia el diseño, implementación y validación de una red municipal segmentada. | Finalizado |
| 18/09 | Definición del escenario de una única sede y distribución funcional por plantas. Identificación de usuarios, Policía Local, servidores, impresoras y puntos de acceso. | Finalizado |
| 19/09 | Diseño inicial de la segmentación lógica. Simplificación desde una segmentación departamental hacia VLAN por plantas y servicios específicos. | Finalizado |
| 20/09 | Definición de las VLAN de usuarios, Policía, servidores, impresoras, gestión y redes Wi-Fi. | Finalizado |
| 21/09 | Desarrollo del esquema de direccionamiento IPv4 y definición de gateways y direcciones fijas representativas. | Finalizado |
| 22/09 | Elaboración de la matriz de comunicaciones permitidas y restringidas. Definición del principio de denegación inter-VLAN por defecto. | Finalizado |
| 23/09 | Diseño de la topología física y lógica: SW-CPD, switches de planta, enlaces troncales, distribución de AP e impresoras. Selección y dimensionamiento preliminar del equipamiento. | Finalizado |
| **24/09** | Preparación del laboratorio virtual: VMware Workstation, redes virtuales, FortiGate-VM y despliegue de AOS-CX Switch Simulator como SW-CPD. Inicio de la comprobación de interfaces y del futuro trunk 802.1Q. | **En curso** |

## Planificación siguiente

| Periodo previsto | Actividad |
|---|---|
| Finales de septiembre – octubre | Configuración de AOS-CX, FortiGate, VLAN, trunks 802.1Q y primeras pruebas de conectividad. |
| Octubre | Despliegue de servidores y clientes representativos. Configuración progresiva de políticas inter-VLAN. |
| Octubre – noviembre | Incorporación de servicios auxiliares, simulación de impresión y de los segmentos Wi-Fi corporativo e invitados. |
| Noviembre | Ejecución sistemática de la batería de pruebas y recopilación de evidencias. |
| Noviembre – diciembre | Análisis de resultados, discusión y elaboración de conclusiones. |
| Diciembre | Revisión y cierre de la memoria, anexos, configuraciones y repositorio. |
| Diciembre – enero | Preparación de presentación, demostración y defensa del TFG. |

> El cronograma podrá ajustarse durante el desarrollo en función de los resultados del laboratorio y de las indicaciones del tutor. Los cambios relevantes quedarán reflejados en el seguimiento del proyecto y en el historial de commits del repositorio.
