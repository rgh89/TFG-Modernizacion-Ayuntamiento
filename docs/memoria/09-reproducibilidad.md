# 9. Reproducibilidad

## 9.1 Principio de reproducibilidad

La reproducibilidad del TFG se apoya en documentar suficientemente el escenario para que otra persona pueda reconstruir el laboratorio y repetir las pruebas sin disponer de las máquinas virtuales originales.

## 9.2 Elementos documentados

El repositorio conserva progresivamente la topología, direccionamiento y VLAN, mapeo de interfaces, configuraciones relevantes, versiones de software, matriz de comunicaciones, procedimiento P01-P19, incidencias y evidencias vinculadas a resultados.

No se almacenarán contraseñas, claves, licencias, ISO, OVA ni discos completos de máquinas virtuales.

## 9.3 Reconstrucción

La secuencia prevista es: preparar redes VMware y LAN Segments; desplegar OPNsense y AOS-CX; crear VLAN, puertos access y trunks; asignar gateways; desplegar servicios; aplicar la matriz definitiva de comunicaciones; preparar clientes; y ejecutar P01-P19 bajo las condiciones documentadas.

## 9.4 Dataset experimental

El TFG no parte de un dataset externo. El conjunto de datos se genera mediante los experimentos del laboratorio. Para cada caso se almacenarán, como mínimo, identificador, RQ/H relacionada, origen, destino o servicio, resultado esperado, resultado observado, cumplimiento y referencia a la evidencia.

El formato definitivo se fijará antes de la ejecución final procurando que sea legible y reutilizable, por ejemplo CSV acompañado de documentación Markdown.

No se afirmará que el dataset es público ni se asignará DOI o licencia hasta que realmente se haya preparado y publicado en condiciones adecuadas.

## 9.5 Limitaciones de reproducibilidad

La virtualización introduce diferencias respecto a una implantación física: numeración y cantidad de interfaces, comportamiento del simulador, rendimiento y ausencia de determinados dispositivos reales. Por ello, la reproducibilidad se refiere al **experimento virtual documentado**, no a una garantía de comportamiento idéntico sobre cualquier hardware de producción.
