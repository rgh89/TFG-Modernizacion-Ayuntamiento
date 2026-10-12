# Borrador de memoria del TFG

> **Documento de trabajo.** Este fichero sirve como borrador maestro para revisar el contenido antes de trasladarlo a la plantilla oficial en Word. Debe mantenerse coherente con la implementación real y con la campaña experimental ya cerrada; cualquier apartado aún incompleto debe identificarse como trabajo de redacción, no como prueba técnica pendiente.

## Título provisional

**Diseño e implementación de una red segmentada y segura para un entorno municipal**

## 1. Introducción y contexto

Las administraciones locales dependen cada vez más de sus infraestructuras de comunicaciones para prestar servicios internos y atender a la ciudadanía. Incluso en ayuntamientos de tamaño reducido, la red corporativa debe dar servicio a puestos de trabajo, servidores, impresoras, puntos de acceso inalámbrico y equipos de administración, manteniendo al mismo tiempo una separación adecuada entre usuarios, servicios y dispositivos.

El presente Trabajo Fin de Grado plantea la modernización de la infraestructura de red de un ayuntamiento ficticio de aproximadamente 45 empleados. El escenario se ha definido con una sede principal, distribuida en varias plantas, y una dependencia de Policía Local. El proyecto parte de una infraestructura funcional pero insuficientemente segmentada y propone una arquitectura basada en switching gestionado, redes VLAN, un firewall OPNsense y separación lógica de los principales servicios municipales.

El trabajo no se limita al diseño teórico. La arquitectura se reproduce en un laboratorio virtual sobre VMware Workstation Pro, utilizando OPNsense como firewall y router inter-VLAN y el simulador AOS-CX para representar el núcleo y los switches de acceso. También se incorporan servicios auxiliares representativos, como Active Directory y DNS sobre Windows Server y un servidor de ficheros Samba sobre Debian.

La finalidad es comprobar experimentalmente que el diseño puede implantarse de forma coherente, que las distintas redes se transportan correctamente mediante IEEE 802.1Q y que las comunicaciones entre segmentos pueden controlarse mediante políticas explícitas de firewall.

## 2. Situación inicial

El escenario de partida representa un ayuntamiento cuya infraestructura de red ha ido creciendo conforme han aparecido nuevas necesidades, sin una separación lógica suficiente entre los diferentes tipos de equipos y servicios.

Se considera una red esencialmente plana o con una segmentación insuficiente, en la que conviven puestos de usuario, servidores, impresoras y otros dispositivos. Esta situación dificulta la aplicación de políticas diferenciadas, aumenta el alcance potencial de una incidencia y complica la administración y el diagnóstico de la infraestructura.

El proyecto conserva aquellos elementos que pueden seguir siendo válidos, como el cableado Cat6, los armarios de comunicaciones y el servidor físico corporativo, y centra la modernización en la electrónica de red, la segmentación lógica y el control de las comunicaciones.

La situación objetivo sustituye este modelo por una arquitectura jerarquizada:

```text
Internet
   |
Routers de operador
   |
OPNsense
   |
Trunk IEEE 802.1Q
   |
SW-CPD
   |------ SW-PBJ
   |------ SW-P1
   |------ SW-P2
   |
Servidores
```

La propuesta permite separar usuarios, Policía Local, servidores, impresoras, gestión y redes inalámbricas, manteniendo OPNsense como punto de encaminamiento y control entre las distintas redes IP.

## 3. Objetivos

### 3.1. Objetivo general

Diseñar, implementar y validar en laboratorio una infraestructura de red segmentada para un entorno municipal, basada en VLAN, switching gestionado y un firewall central capaz de controlar las comunicaciones entre segmentos.

### 3.2. Objetivos específicos

- Analizar las necesidades de un escenario municipal de tamaño reducido.
- Diseñar una topología física y lógica adaptada a la distribución del Ayuntamiento.
- Definir un esquema de VLAN y direccionamiento IPv4 que separe usuarios, servicios, gestión y redes inalámbricas.
- Configurar enlaces troncales IEEE 802.1Q entre el firewall y los switches y entre los diferentes switches.
- Utilizar OPNsense como gateway de las VLAN y como punto central de aplicación de las políticas de comunicación.
- Incorporar servicios corporativos representativos de directorio, DNS y almacenamiento compartido.
- Separar la red inalámbrica corporativa de la red de acceso público.
- Aplicar una política basada en autorización explícita de las comunicaciones necesarias y denegación del resto.
- Validar la solución mediante una matriz de pruebas reproducibles, incluyendo comunicaciones permitidas y bloqueadas.
- Documentar la arquitectura, configuración, incidencias y resultados obtenidos.

## 4. Alcance y delimitación

El alcance principal comprende la red local municipal: segmentación VLAN, switching gestionado, trunks 802.1Q, routing inter-VLAN y filtrado mediante OPNsense, Wi-Fi corporativa y pública, servidores representativos, impresoras y administración de la infraestructura.

El laboratorio reproduce únicamente los componentes necesarios para validar técnicamente la arquitectura. No se pretende virtualizar todos los puestos ni todos los dispositivos de un ayuntamiento real, sino utilizar equipos representativos de cada segmento.

Active Directory, DNS y Samba se incorporan como servicios auxiliares necesarios para comprobar que una red segmentada sigue permitiendo el acceso controlado a servicios corporativos. Su despliegue no convierte el trabajo en un proyecto específico de administración de sistemas o de Active Directory.

Quedan fuera del alcance principal el análisis formal de riesgos MAGERIT, la adecuación completa al Esquema Nacional de Seguridad, un SIEM, la implantación de IDS/IPS, el hardening exhaustivo, la alta disponibilidad del firewall y otros controles avanzados de ciberseguridad. Estos elementos constituyen posibles líneas de continuidad posteriores.

## 5. Diseño de la solución

### 5.1. Arquitectura física y lógica

La arquitectura propuesta sitúa OPNsense en el perímetro de la red y un switch principal, SW-CPD, como punto de concentración de la infraestructura interna. Desde SW-CPD parten enlaces troncales hacia los switches de cada planta.

Los servidores se conectan directamente a SW-CPD. Esta decisión evita transportar innecesariamente la VLAN de servidores hacia switches donde no existen equipos pertenecientes a dicha red.

En una implantación real se prevén cuatro switches gestionados:

- SW-CPD, situado en el CPD.
- SW-PBJ, para Planta Baja y Policía Local.
- SW-P1, para Planta 1.
- SW-P2, para Planta 2.

Los enlaces entre switches utilizan el cableado Cat6 existente y transportan únicamente las VLAN necesarias en cada zona.

### 5.2. Segmentación VLAN

| VLAN | Nombre | Red | Gateway |
|---:|---|---|---|
| 10 | PLANTA_BAJA | 192.168.10.0/24 | 192.168.10.1 |
| 20 | PLANTA_1 | 192.168.20.0/24 | 192.168.20.1 |
| 30 | PLANTA_2 | 192.168.30.0/24 | 192.168.30.1 |
| 40 | POLICIA | 192.168.40.0/24 | 192.168.40.1 |
| 50 | SERVIDORES | 192.168.50.0/24 | 192.168.50.1 |
| 60 | IMPRESORAS | 192.168.60.0/24 | 192.168.60.1 |
| 70 | GESTION | 192.168.70.0/24 | 192.168.70.1 |
| 80 | WIFI_CORP | 192.168.80.0/24 | 192.168.80.1 |
| 90 | WIFI_PUBLICA | 192.168.90.0/24 | 192.168.90.1 |

La VLAN segmenta el dominio de capa 2. Los equipos pertenecientes a redes diferentes necesitan encaminamiento de capa 3 para comunicarse. En la solución propuesta esta función la realiza OPNsense, que además aplica las reglas de firewall.

La asignación funcional de usuarios cableados es:

- VLAN10: Alcaldía y Registro.
- VLAN20: Secretaría e Intervención/Tesorería.
- VLAN30: Urbanismo e Informática.
- VLAN40: Policía Local.

Los departamentos no se identifican directamente con las VLAN. Varias áreas pueden compartir un mismo segmento de red mientras Active Directory permite mantener separadas las identidades y autorizaciones de los usuarios.

### 5.3. Trunks

El trunk principal OPNsense–SW-CPD transporta las VLAN 10, 20, 30, 40, 50, 60, 70, 80 y 90.

Los trunks hacia las plantas se restringen a las VLAN necesarias:

| Enlace | VLAN transportadas |
|---|---|
| SW-CPD → SW-PBJ | 10, 40, 60, 70, 80, 90 |
| SW-CPD → SW-P1 | 20, 60, 70, 80, 90 |
| SW-CPD → SW-P2 | 30, 60, 70, 80, 90 |

VLAN50 SERVIDORES no se transporta a SW-P2 porque los servidores se conectan directamente a SW-CPD.

## 6. Entorno de laboratorio

El laboratorio se ejecuta sobre VMware Workstation Pro en un equipo anfitrión Windows 11 Pro con 32 GB de RAM.

Se utilizan:

- OPNsense Community Edition como firewall y router inter-VLAN.
- AOS-CX Switch Simulator 10.18.0001 para representar los cuatro switches.
- Windows Server 2022 para SRV-DC01.
- Debian para SRV-FS01.
- Clientes Windows representativos de las VLAN.
- Redes virtuales VMware y LAN Segments para reproducir enlaces físicos y trunks.

En OPNsense, la interfaz em2 actúa como interfaz padre del trunk 802.1Q y no dispone de direccionamiento IP propio. Sobre ella se crean las subinterfaces VLAN, cada una con su gateway correspondiente.

VMnet1 se utiliza exclusivamente como red auxiliar de administración fuera de banda del laboratorio. No debe confundirse con VLAN70 GESTION, que sí forma parte de la arquitectura municipal.

## 7. Implementación realizada

### 7.1. Switching

Se han desplegado cuatro instancias del simulador AOS-CX: SW-CPD, SW-PBJ, SW-P1 y SW-P2.

Se ha validado experimentalmente el mapeo entre los adaptadores VMware y las interfaces del simulador. Durante estas pruebas se comprobó que el estado visual de una interfaz no era suficiente para deducir qué adaptador virtual le correspondía, por lo que se utilizaron tablas MAC, ARP y generación controlada de tráfico.

Los trunks entre SW-CPD y los switches de planta están configurados con las VLAN necesarias en cada enlace. Los equipos representativos de las VLAN cableadas alcanzan sus gateways mientras permanece habilitada una regla ICMP de diagnóstico.

Las direcciones de gestión previstas en VLAN70 son:

- SW-CPD: 192.168.70.10.
- SW-PBJ: 192.168.70.11.
- SW-P1: 192.168.70.12.
- SW-P2: 192.168.70.13.

### 7.2. OPNsense

OPNsense dispone de una interfaz WAN, una interfaz auxiliar de administración del laboratorio y una interfaz dedicada al trunk 802.1Q. Se han creado y asignado las nueve VLAN del diseño.

El firewall actúa como gateway de cada segmento. Durante la fase de construcción se han utilizado reglas ICMP temporales para separar problemas de switching, routing y filtrado. Estas reglas se retirarán antes de ejecutar la matriz definitiva de pruebas.

Kea DHCP se encuentra configurado para las redes inalámbricas:

- WIFI_CORP: 192.168.80.50–192.168.80.200.
- WIFI_PUBLICA: 192.168.90.50–192.168.90.200.

La política definitiva seguirá el criterio de denegación por defecto y autorización explícita de los servicios necesarios.

### 7.3. Active Directory y DNS

SRV-DC01 utiliza la dirección 192.168.50.10/24 y presta los servicios Active Directory Domain Services y DNS.

Se ha creado el dominio:

`aytoriesgosa.local`

La estructura organizativa diferencia usuarios, equipos, servidores y grupos. Se han creado grupos representativos de los departamentos municipales, entre ellos Alcaldía, Registro, Secretaría, Intervención, Urbanismo, Informática y Policía.

El servidor DNS resuelve el dominio interno y dispone de una zona de búsqueda inversa para la red de servidores. Se ha validado la resolución directa e inversa.

### 7.4. Servidor de ficheros

SRV-FS01 utiliza Debian y la dirección 192.168.50.11/24. El servidor está integrado en el dominio `aytoriesgosa.local` y se ha comprobado la resolución de usuarios y grupos del directorio.

Samba se utiliza para representar el servicio corporativo de almacenamiento compartido. Se han preparado recursos comunes y departamentales con permisos diferenciados. La validación de accesos permitidos y denegados se incorporará a la matriz final de pruebas.

## 8. Metodología de validación

La construcción del laboratorio sigue una metodología incremental. Antes de modificar varias capas simultáneamente se comprueba hasta qué punto llega el tráfico.

El recorrido general utilizado para el diagnóstico es:

```text
PC
 → interfaz virtual
 → LAN Segment
 → puerto access
 → VLAN
 → switch de planta
 → trunk entre switches
 → SW-CPD
 → trunk 802.1Q
 → em2 de OPNsense
 → interfaz VLAN
 → regla de firewall
 → destino
```

Entre las herramientas de comprobación utilizadas se encuentran las tablas MAC y ARP, ping, capturas de paquetes y revisión de la configuración efectiva de los switches y del firewall.

Este procedimiento permitió, por ejemplo, demostrar la llegada de tramas etiquetadas VLAN70 a OPNsense antes de autorizar ICMP. De esta forma se diferenció un problema de transporte de capa 2 de un bloqueo producido por la política del firewall.

## 9. Estado actual y trabajo pendiente

A fecha de esta versión, la segmentación principal, los cuatro switches, los trunks, los gateways, Active Directory/DNS y el servidor Debian/Samba se encuentran desplegados.

Se encuentran pendientes de cierre o validación final:

1. Unión y pruebas definitivas de los clientes representativos con el dominio.
2. Administración desde PC-IT y restricciones de acceso administrativo.
3. Validación representativa de impresoras en VLAN60.
4. Cierre de WIFI_CORP y WIFI_PUBLICA, incluyendo aislamiento.
5. Incorporación de una segunda WAN y validación de failover en OPNsense.
6. Sustitución de reglas temporales por la matriz definitiva de firewall.
7. Protección definitiva de VLAN70 GESTION.
8. Ejecución y registro de la matriz final P01–P19, ampliándola si el failover WAN requiere una prueba adicional.
9. Documentación de inventario y CPD mediante NetBox como herramienta complementaria.
10. Consolidación de evidencias, resultados y conclusiones.

## 10. Decisiones e incidencias relevantes

Durante el desarrollo se evaluó inicialmente FortiGate-VM. La edición de evaluación disponible imponía limitaciones que impedían reproducir con fidelidad la matriz de políticas prevista. Se decidió sustituirlo por OPNsense para evitar adaptar artificialmente el diseño a las restricciones del producto de laboratorio.

También se detectaron diferencias entre la numeración conceptual de puertos físicos y las interfaces realmente disponibles en la OVA de AOS-CX. Por este motivo, la memoria distinguirá entre la numeración utilizada en el laboratorio y la distribución prevista para una implantación física.

Tras determinados apagados del simulador se observaron pérdidas de configuración, por lo que se incorporó la verificación de la configuración guardada como parte del procedimiento del laboratorio. Esta incidencia se considera propia del entorno de simulación y no se extrapola automáticamente al equipamiento físico propuesto.

## 11. Próximos apartados de la memoria

Este borrador se completará progresivamente con:

- metodología formal y diseño de las pruebas;
- política definitiva de firewall;
- redundancia WAN;
- resultados P01–P19;
- análisis de resultados;
- presupuesto final;
- planificación de una implantación real;
- reproducibilidad;
- conclusiones;
- referencias;
- declaración de uso de IA;
- anexos técnicos y evidencias.

---

### Nota de revisión para tutor

La arquitectura y el laboratorio se encuentran suficientemente avanzados para revisar el enfoque general antes de cerrar la fase experimental. En particular, interesa confirmar con el tutor que el alcance, el nivel de detalle de los servicios auxiliares y la metodología de validación son adecuados para el TFG antes de desarrollar la redacción definitiva de resultados y conclusiones.


## Estado editorial tras cierre experimental

La campaña P01-P19 ha finalizado con **P01-P15 PASS, P16 PARCIAL y P17-P19 PASS**. Este borrador pasa a ser material de apoyo; la redacción académica canónica se mantiene por capítulos en `docs/memoria/00-13`. P16 debe conservarse como limitación experimental y no reinterpretarse como PASS.
