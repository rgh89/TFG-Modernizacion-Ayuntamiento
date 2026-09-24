# Registro de incidencias

Este documento conserva incidencias técnicas que aportan información relevante sobre el proceso de implementación.

## INC-01 — Solapamiento de direccionamiento en VMware

**Fecha:** 24/09/2026  
**Estado:** Resuelta.

### Situación
VMnet8 utilizaba inicialmente la red `192.168.60.0/24`.

### Problema
Ese direccionamiento coincidía con la red reservada en el diseño para la VLAN 60 (IMPRESORAS), lo que podía provocar ambigüedades y conflictos durante las pruebas.

### Resolución
Se modificó VMnet8 y se asignó la red `172.16.250.0/24`.

### Resultado
La red NAT de VMware queda separada del direccionamiento interno definido para las VLAN del escenario municipal.

### Aprendizaje
La planificación del direccionamiento del entorno de virtualización debe comprobarse conjuntamente con el direccionamiento lógico de la arquitectura simulada.
