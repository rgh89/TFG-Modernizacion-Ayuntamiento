# 4. Experimentos y resultados

> **No introducir resultados supuestos. Este capítulo se completará exclusivamente con resultados obtenidos realmente en el laboratorio.**

## 4.1 Resultados asociados a RQ1: segmentación mediante VLAN y enlaces troncales

Se comprobará la pertenencia de los dispositivos a las VLAN correspondientes, su propagación mediante trunks y la separación lógica entre segmentos.

## 4.2 Resultados asociados a RQ2: control de comunicaciones mediante firewall

Las pruebas procederán de la matriz de comunicaciones y comprobarán separadamente los flujos permitidos y los bloqueados.

La validación técnica inicial de VLAN70 ha mostrado un caso útil para documentar posteriormente: la captura sobre el trunk demostró que una solicitud ICMP etiquetada llegaba a OPNsense, pero la ausencia de una regla en la interfaz impedía la respuesta. Tras crear una regla ICMP temporal hacia el propio firewall, la comunicación respondió. Se formalizará como resultado únicamente cuando se integre en el plan de pruebas definitivo.

## 4.3 Resultados asociados a RQ3: separación de accesos inalámbricos

Se comprobará que el acceso corporativo y el de invitados quedan en segmentos diferentes y que los invitados no alcanzan recursos internos restringidos.

## 4.4 Resultados globales

Se calculará el cumplimiento por RQ/H y el porcentaje global después de ejecutar el conjunto definitivo P01–P19.