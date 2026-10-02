# Estado heredado del TFG de Informática

> Documento vivo. Debe cerrarse cuando finalice el TFG de Informática. Su finalidad es registrar qué seguridad ya existe antes de iniciar el futuro TFG de Ciberseguridad.

## Controles que previsiblemente heredará el escenario
- segmentación VLAN;
- OPNsense como firewall inter-VLAN;
- política de denegación por defecto entre segmentos;
- permisos explícitos por necesidad;
- Wi-Fi pública aislada;
- VLAN de gestión;
- administración restringida desde PC-IT;
- separación de servidores;
- AD/DNS;
- permisos de recursos Samba basados en identidad/grupos;
- cuentas administrativas separadas cuando proceda;
- inventario técnico/NetBox;
- registros y evidencias de pruebas funcionales.

Solo se marcarán como heredados definitivos los controles realmente validados al cierre.

## Aspectos reservados para profundización en Ciberseguridad
- MAGERIT;
- análisis formal de riesgos;
- estudio/adecuación ENS;
- clasificación de activos;
- hardening sistemático;
- gestión de vulnerabilidades;
- DMZ y publicación segura de un servicio web;
- IDS/IPS;
- SIEM/Wazuh;
- correlación y casos de uso;
- respuesta a incidentes;
- análisis de riesgo residual;
- continuidad/DRP;
- pruebas específicas de seguridad antes/después.

## Principio metodológico

El TFG de Informática no se dejará deliberadamente inseguro. Ciberseguridad partirá de una infraestructura razonablemente configurada y estudiará controles más profundos, riesgos, detección, resiliencia y cumplimiento.

## Estado a congelar antes de comenzar Ciberseguridad

Al terminar Informática:
1. snapshot/copia de VMs;
2. export de OPNsense;
3. configuraciones de switches;
4. configuración de AD/DNS;
5. Samba/permisos;
6. inventario NetBox;
7. versiones;
8. reglas finales;
9. P01-P19;
10. evidencias y limitaciones.

Ese conjunto será la línea base reproducible del futuro TFG.
