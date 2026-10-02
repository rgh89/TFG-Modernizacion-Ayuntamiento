# Dependencias de servicios y componentes

## Objetivo
Documentar qué componentes necesitan otros para funcionar. En Informática ayuda a justificar la arquitectura; en Ciberseguridad servirá como entrada para activos, dependencias, impacto, MAGERIT y continuidad.

## Cadena general
Usuario/cliente → switch de acceso → trunk/core → OPNsense → red de destino → servicio

## Dependencias principales

### Active Directory / DNS
Los clientes de dominio dependen de:
- conectividad hasta VLAN50;
- reglas OPNsense adecuadas;
- SRV-DC01;
- DNS corporativo;
- servicios de Active Directory.

Una caída de DNS/AD puede afectar autenticación, resolución de nombres y acceso a recursos dependientes del dominio.

### Samba
Acceso a recursos:
cliente → red → OPNsense → SRV-FS01 → identidad/grupo de AD → permisos Linux/Samba.

Por tanto, la disponibilidad funcional del recurso depende tanto de SRV-FS01 como de la identidad corporativa y de la conectividad.

### OPNsense
Es gateway inter-VLAN y punto de aplicación de política. Su indisponibilidad afecta comunicaciones entre redes y salida a Internet, aunque tráfico de capa 2 dentro de una misma VLAN puede seguir dependiendo solo de switching.

### SW-CPD
Concentra enlaces con OPNsense, switches de planta y servidores. Es un componente de elevada dependencia dentro del diseño actual y deberá considerarse en el futuro análisis de continuidad/riesgo.

### Switches de planta
Su fallo afecta principalmente a los usuarios/servicios conectados a esa planta, mientras que el resto de la topología puede permanecer operativo.

### Wi-Fi
AP → puerto trunk → VLAN70/80/90 → switching → OPNsense.
La gestión del AP, Wi-Fi corporativa y pública comparten infraestructura física pero se separan lógicamente.

## Uso futuro en Ciberseguridad
Este documento no asigna todavía valores de criticidad ni riesgo. En el futuro TFG se transformarán estas dependencias en:
- activos;
- servicios soportados;
- dependencias;
- impacto;
- amenazas;
- salvaguardas;
- continuidad;
- riesgo residual.
