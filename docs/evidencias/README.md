# Evidencias del laboratorio

Este directorio reúne las evidencias técnicas de implementación y de la campaña experimental. El objetivo es conservar pruebas que acrediten afirmaciones concretas, no capturas decorativas.

## Documentos canónicos

- `registro-evidencias.md`: índice maestro EV-XX.
- `plan-demostraciones-P01-P19.md`: qué demostrar, qué evidencia obtener y cómo nombrarla.

Los subdirectorios históricos `01_entorno`, `02_switching`, `03_fortigate`, `04_servidores` y `05_pruebas` proceden de la fase inicial. En particular, `03_fortigate` se conserva solo como antecedente porque FortiGate-VM fue sustituido por OPNsense para la implementación principal.

## Organización final recomendada

Las nuevas evidencias se clasificarán conceptualmente por arquitectura/VMware, switching/VLAN, OPNsense/firewall, AD/DNS, Samba, impresión, Wi-Fi, DMZ, VPN, failover y persistencia. La ruta y el nombre exactos de cada evidencia se fijan en el plan P01-P19.

## Criterios

- Cada evidencia debe probar una afirmación concreta.
- Para una prueba negativa conviene conservar tanto el resultado del cliente como el log BLOCK de OPNsense cuando sea posible.
- No repetir una prueba ya validada si existe evidencia suficiente y reutilizable.
- No incluir contraseñas, claves privadas, PSK, licencias, ISO, OVA ni discos virtuales.
- Las capturas originales pueden conservarse localmente; GitHub debe contener únicamente la selección necesaria para memoria, anexos y reproducibilidad.
- Los identificadores EV-XX son estables y deben coincidir con el registro maestro.

## Estado

La implementación funcional se considera cerrada. La fase actual es seleccionar/obtener las evidencias finales de P01-P19 y trasladar sus resultados a `docs/pruebas/resultados.csv` y al capítulo 7 de la memoria.
