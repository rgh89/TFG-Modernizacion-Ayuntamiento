# AOS-CX

Configuraciones sanitizadas y verificadas del switching virtual utilizado en el laboratorio.

## Equipos validados

| Equipo | Gestión | Función |
|---|---|---|
| SW-CPD | 192.168.70.10 | distribución/CPD |
| SW-PBJ | 192.168.70.11 | acceso planta baja/Policía |
| SW-P1 | 192.168.70.12 | acceso planta 1 |
| SW-P2 | 192.168.70.13 | acceso planta 2 |

Versión observada en P19: **AOS-CX Virtual 10.18.0001**.

Los trunks y VLAN finales se documentan en `docs/implementacion/GUIA-REPRODUCCION-LABORATORIO.md` y `docs/implementacion/despliegue-switches-planta.md`.

Las configuraciones de los cuatro switches se guardaron mediante las opciones de persistencia disponibles en la interfaz de administración. No se dispone de capturas finales que acrediten la ejecución de `write memory` ni un contraste entre `running-config` y `startup-config`.

No se incorporan secretos ni volcados innecesarios. Las configuraciones completas solo deben añadirse cuando estén saneadas.
