# 3. Metodología

## 3.1 Diseño experimental

El TFG se plantea como una investigación aplicada de carácter experimental. Para cada prueba se establecerá el comportamiento esperado antes de ejecutarla y posteriormente se registrará el observado. Las variables independientes serán principalmente la asignación a VLAN, trunks, políticas del firewall y asociación de los accesos inalámbricos; las dependientes serán los resultados de conectividad, aislamiento y autorización o bloqueo.

Durante la implementación se seguirá además un método de diagnóstico por capas: equipo → puerto access → VLAN → switch → trunk 802.1Q → interfaz física de OPNsense → interfaz VLAN → regla de firewall → destino. Herramientas como ping, tablas MAC, estado de interfaces, logs y captura de paquetes permitirán determinar hasta qué punto llega el tráfico antes de modificar configuraciones.

## 3.2 Dataset

No se utiliza un dataset externo. Los datos experimentales serán generados durante las pruebas. Cada observación contendrá identificador, RQ/H asociada, condiciones, acción, resultado esperado y resultado observado.

## 3.3 Métricas y baselines

La principal métrica será el porcentaje de pruebas cuyo resultado observado coincida con el esperado. Se calculará globalmente y por RQ/H. Se distinguirán además flujos autorizados correctamente permitidos, flujos restringidos correctamente bloqueados, segmentación VLAN y aislamiento de invitados.

Como baseline se utilizará el escenario inicial con segmentación lógica limitada. La matriz de comunicaciones se definirá antes de ejecutar las pruebas para evitar adaptar los criterios a los resultados.