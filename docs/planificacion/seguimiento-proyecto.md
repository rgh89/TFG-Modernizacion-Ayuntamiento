# Seguimiento del proyecto

Registro resumido de los principales hitos, decisiones y resultados del desarrollo del TFG. No pretende documentar cada operación realizada, sino conservar la trazabilidad de las decisiones técnicas más relevantes.

## 01/09/2026 – Inicio del anteproyecto
- Planteamiento inicial de la modernización tecnológica de un ayuntamiento de pequeño tamaño.
- Identificación preliminar de ámbitos de trabajo: red, firewall, servidores, servicios corporativos y seguridad.

## 05/09/2026 – Delimitación inicial
- Definición de un escenario municipal ficticio pero representativo.
- Primera aproximación a necesidades de segmentación, conectividad, servicios y administración.

## 09/09/2026 – Desarrollo del anteproyecto
- Elaboración de objetivos y justificación.
- Definición de una metodología inicial basada en diseño, implementación y comprobación de la solución.

## 12/09/2026 – Revisión del alcance
- Revisión de la propuesta para evitar un alcance excesivo.
- Identificación de elementos que posteriormente podrían reservarse para trabajos específicos de ciberseguridad o comunicaciones.

## 16/09/2026 – Aceptación del anteproyecto
- Aceptación del anteproyecto.
- Inicio de la fase de desarrollo técnico del TFG.

## 17/09/2026 – Reorientación y cierre progresivo del alcance
- Se centra el TFG en el diseño e implementación de una red segmentada y segura para un entorno municipal.
- Se dejan fuera del núcleo del proyecto la implantación completa de GPO, VPN, copias de seguridad, NAS, ENS, MAGERIT y otras ampliaciones no necesarias para validar la red.

## 18/09/2026 – Escenario y distribución física
- Se establece una única sede municipal distribuida en tres plantas.
- Se sitúa el CPD en la segunda planta.
- Se define la distribución de usuarios, Policía Local, servidores, impresoras y puntos de acceso.

## 19/09/2026 – Segmentación por zonas
- Se sustituye una propuesta de VLAN excesivamente departamental por una estructura más sencilla basada en plantas y funciones diferenciadas.
- Policía Local permanece como segmento independiente.
- Informática se integra en PLANTA_2 y sus privilegios administrativos se controlarán mediante políticas específicas.

## 20/09/2026 – Plan de VLAN
- Definición de nueve VLAN: PLANTA_BAJA, PLANTA_1, PLANTA_2, POLICIA, SERVIDORES, IMPRESORAS, GESTION, WIFI_CORP y WIFI_INVITADOS.
- Se adopta una política general de separación lógica y control explícito de comunicaciones.

## 21/09/2026 – Direccionamiento
- Asignación de una red /24 a cada VLAN para simplificar administración, documentación y laboratorio.
- Definición de gateways, servidores, equipos de gestión, puestos de Informática e impresoras.
- DHCP reservado inicialmente a las redes Wi-Fi corporativa y de invitados.

## 22/09/2026 – Matriz de comunicaciones
- Definición previa de flujos permitidos y bloqueados.
- Se adopta el criterio de denegación inter-VLAN por defecto.
- Se diferencian servicios de usuario y administración, incluyendo acceso de Informática a gestión e interfaces administrativas de impresoras.

## 23/09/2026 – Arquitectura y equipamiento
- Diseño de la topología con un switch de distribución en CPD y tres switches de acceso.
- Selección de HPE Networking Instant On 1960 para la propuesta física y AP22 para la red inalámbrica.
- Selección de FortiGate 120G como firewall central.
- Se mantiene el cableado estructurado Cat 6 existente.
- Se desarrolla un presupuesto orientativo dentro del límite de 15.000 € IVA incluido.

## 24/09/2026 – Inicio del laboratorio
- VMware Workstation preparado como plataforma de virtualización.
- La red NAT de laboratorio se sitúa en 172.16.250.0/24 para evitar solapamiento con la VLAN 60 (192.168.60.0/24).
- Importación de FortiGate-VM con FortiOS 7.6.7.
- Preparación de un segmento de laboratorio denominado TFG-TRUNK.
- Descarga, importación y primer arranque de AOS-CX Switch Simulator 10.18.0001 como SW-CPD.
- Inicio de la identificación de interfaces para establecer posteriormente el trunk 802.1Q entre FortiGate y SW-CPD.

## Próximos hitos
- Completar la administración y mapeo de interfaces de SW-CPD.
- Levantar el primer trunk 802.1Q FortiGate–SW-CPD.
- Validar inicialmente VLAN 10 y VLAN 50.
- Incorporar progresivamente el resto de segmentos.
- Desplegar los servicios auxiliares y clientes representativos.
- Aplicar las políticas definidas en la matriz de comunicaciones.
- Ejecutar y registrar la batería de pruebas.
- Analizar resultados y elaborar conclusiones a partir de evidencias reales.

## Criterio de seguimiento
Las fechas de este documento reflejan hitos de planificación y desarrollo. La trazabilidad técnica adicional se conserva mediante los commits del repositorio, configuraciones sanitizadas y evidencias seleccionadas del laboratorio.
