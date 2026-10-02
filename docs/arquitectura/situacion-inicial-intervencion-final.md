# Situación inicial, intervención y situación final

> Documento de trazabilidad del escenario ficticio. Las características iniciales se fijan como hipótesis de diseño del TFG y no como descripción de una infraestructura municipal real.

## 1. Situación inicial

El escenario de partida representa un ayuntamiento pequeño con una infraestructura funcional pero con una organización de red insuficiente para las necesidades actuales.

Características fijadas para el escenario:
- red local esencialmente plana;
- separación insuficiente entre usuarios, servidores, impresoras, Wi-Fi y administración;
- equipamiento de acceso sin una política homogénea de gestión/segmentación;
- router del operador como elemento principal de salida a Internet;
- ausencia de un control inter-VLAN equivalente al que se implantará con OPNsense;
- servidores y recursos corporativos accesibles sin la separación lógica propuesta;
- Wi-Fi corporativa/pública sin el modelo de aislamiento definido en el proyecto;
- documentación técnica e inventario mejorables.

No se atribuirán al escenario inicial modelos concretos de equipos ni deficiencias no fijadas y documentadas.

## 2. Problema

La principal limitación no es la falta de conectividad, sino que distintos tipos de activos y usuarios comparten una infraestructura con separación y control insuficientes. Esto dificulta aplicar mínimo privilegio, aislar servicios, administrar la red y demostrar qué comunicaciones son necesarias.

## 3. Intervención

El proyecto introduce:
- switches gestionables;
- VLAN por función/ubicación;
- trunks IEEE 802.1Q;
- OPNsense como gateway y firewall inter-VLAN;
- VLAN específica de gestión;
- separación de servidores e impresoras;
- Wi-Fi corporativa y pública diferenciadas;
- AD DS/DNS y servidor Samba como servicios representativos;
- estación PC-IT para administración;
- reglas explícitas y denegación por defecto entre redes;
- pruebas reproducibles;
- inventario/documentación técnica mediante NetBox como complemento.

## 4. Situación final prevista

La red final mantiene la funcionalidad municipal pero incorpora separación lógica, control de flujos y administración estructurada.

Internet → router operador → OPNsense → SW-CPD → switches de planta → usuarios/servicios

OPNsense realiza routing y filtrado entre VLAN. Los switches realizan la segmentación de capa 2 y transportan únicamente las VLAN necesarias por cada trunk.

## 5. Criterio de comparación

La memoria deberá comparar al menos:
- segmentación;
- control de acceso entre redes;
- separación de Wi-Fi pública;
- gestión de infraestructura;
- organización de servidores/impresoras;
- trazabilidad de configuraciones;
- documentación e inventario;
- capacidad de prueba y diagnóstico.

El TFG no presentará la situación final como una certificación de seguridad. La evaluación formal de riesgos y adecuación avanzada se reserva para el futuro TFG de Ciberseguridad.
