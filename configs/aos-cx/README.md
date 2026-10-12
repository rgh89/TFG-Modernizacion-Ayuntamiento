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

En los cuatro switches se ejecutó `write memory`. P19 contrastó `running-config` y `startup-config` sin diferencias relevantes en la configuración documentada.

No se incorporan secretos ni volcados innecesarios. Las configuraciones completas solo deben añadirse cuando estén saneadas.
