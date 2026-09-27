# FortiGate-VM — despliegue inicial y cambio de plataforma

## Estado

**Despliegue discontinuado como firewall principal del laboratorio.**

Se importó FortiGate-VM con FortiOS 7.6.7 en VMware Workstation y se verificaron el arranque, la conectividad WAN y el enlace virtual previsto hacia SW-CPD.

## Motivo del cambio

La licencia de evaluación disponible imponía restricciones que condicionaban la reproducción completa de la matriz de comunicaciones del TFG. En lugar de reducir el número de reglas o ejecutar escenarios artificialmente fragmentados para adaptarse a la licencia, se decidió utilizar OPNsense Community Edition como firewall principal del laboratorio.

Esta decisión no invalida el trabajo realizado: se conserva como antecedente de selección tecnológica e incidencia real de laboratorio.

## Elementos que se mantienen

El cambio de plataforma no modifica:
- las nueve VLAN;
- el direccionamiento IP;
- el trunk 802.1Q hacia SW-CPD;
- la política de denegación inter-VLAN por defecto;
- la matriz de comunicaciones;
- DHCP para WIFI_CORP y WIFI_INVITADOS;
- NAT y salida a Internet;
- el plan de pruebas P01-P19.

## Trazabilidad

Las evidencias de FortiGate-VM obtenidas antes del cambio se conservarán como parte del proceso de diseño y resolución de incidencias. No se presentará FortiGate como plataforma utilizada para los resultados finales si las pruebas se ejecutan sobre OPNsense.
