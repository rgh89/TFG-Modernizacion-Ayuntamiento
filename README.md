# TFG - Diseño e implementación de una red segmentada y segura para un entorno municipal

Repositorio de trabajo del Trabajo Fin de Grado de Ingeniería Informática.

El proyecto plantea la modernización de la red de una sede municipal de aproximadamente 45 empleados mediante la sustitución de la electrónica de comunicaciones existente y el diseño, implementación y validación de una arquitectura segmentada.

## Alcance principal

- Sustitución de switches no gestionables o insuficientes por switches gestionables HPE Networking Instant On.
- Sustitución de los puntos de acceso existentes por AP gestionables Instant On.
- Segmentación mediante VLAN.
- Enlaces troncales IEEE 802.1Q.
- FortiGate como gateway y punto de control entre VLAN.
- Separación entre Wi-Fi corporativa y Wi-Fi de invitados.
- Validación mediante laboratorio y pruebas reproducibles.

Se reutilizan el cableado estructurado Cat 6, los armarios de comunicaciones, el servidor físico y los servicios corporativos existentes. Active Directory, DNS y el servicio de archivos se reproducen únicamente como servicios auxiliares para validar la red.

Quedan fuera del alcance la implantación completa de Active Directory/GPO, VPN, copias de seguridad, almacenamiento, multisede y la adecuación completa al ENS.

## Documentación

La documentación técnica se desarrolla progresivamente en `docs/`. El diseño de red se encuentra principalmente en `docs/arquitectura/` y el presupuesto provisional en `docs/presupuesto/`.

El repositorio se utilizará también para conservar configuraciones saneadas, plan de pruebas, resultados y evidencias del laboratorio, sin incluir imágenes de máquinas virtuales, credenciales ni otros ficheros sensibles.
