# Cierre documental y custodia de evidencias (19/10/2026)

## Alcance de esta comprobación

Se ha cotejado el archivo externo `Informe(1).zip` con el registro de evidencias y la selección académica comunicada para P01-P19. El inventario externo clasifica **165 archivos**: 161 imágenes y cuatro exportaciones auxiliares de configuración/datos. El ZIP también contiene entradas de directorio; por ello el número bruto de entradas del ZIP es distinto. Los 165 ficheros están distribuidos en P01-P19 (163) y OTROS (2).

Este cotejo se refiere al material facilitado para la auditoría, no implica que todas las capturas estén incorporadas físicamente al DOCX ni que todas se hayan subido al repositorio GitHub. **No atribuir a Git evidencias que siguen únicamente en custodia externa.**

## Resultados que deben mantenerse

- **P01-P15: PASS.**
- **P16: PARCIAL.** Selección final de tres imágenes, bajo sus nombres originales:
  - `P16_EV01_identidad_servicios_web01.png`
  - `P16_EV02_aislamiento_dmz_red_interna.png`
  - `P16_EV03_identidad_cliente_externo.png`
  Se observaron funcionamiento local del servicio, aislamiento de los recursos internos evaluados e identidad del cliente externo simulado. Se configuró DNAT TCP/443, pero **no se demostró la publicación HTTPS exterior de extremo a extremo**. No hay que citar EV04, DIAG01 o una supuesta captura SYN-RECV como evidencias finales.
- **P17-P19: PASS.** P18 valida failover/failback funcional, no alta disponibilidad integral ni tiempos de conmutación medidos.
- **P19:** las evidencias principales del anexo corresponden a inventario/redes/adaptadores/interfaces/VLAN y versión/backup de OPNsense (EV01, EV02, EV03, EV04, EV05, EV07, EV08). El guardado de AOS-CX se efectuó desde la interfaz de administración, sin atribuir capturas CLI de `write memory` o `startup-config` a la selección final.

## Material de custodia privada y alertas de seguridad

El ZIP examinado incluye `P19_EV43_SW-CPD_config_persistente.png`, `P19_EV44_SW-P2_config_persistente.png`, `P19_EV45_SW-PBJ_config_persistente.png` y `P19_EV46_SW-P1_config_persistente.png`, identificadas en la auditoría por contener hashes de credenciales de administración visibles. **No versionarlas ni insertarlas sin censura irreversible y comprobación visual posterior.** Si esos hashes corresponden a sistemas reutilizados, corresponde renovar credenciales y revisar exposición.

También contiene `P19_OPNsense_config.xml` y `config-OPNsense.internal-20261012153644.xml`: copias binarias idénticas. Se conservarán fuera de Git, igual que cualquier archivo con contraseñas, PSK o claves WireGuard. `aliases.json` y `download_rules.csv` requieren revisión antes de cualquier publicación.

No subir VM, ISO, OVA, VMDK, copias XML completas ni capturas con secretos. Si un día se publica una selección saneada, comprobar **cada fichero** antes de escribirlo y registrar su nombre, SHA-256, prueba y pie de figura. No es necesario cambiar la estructura de directorios hasta disponer de una selección definitiva auditada.

## Trazabilidad y límite de reproducibilidad

La matriz académica de evidencias se conserva en `docs/memoria/MATRIZ-MAESTRA-MAQUETACION-EVIDENCIAS.md`; los resultados de pruebas en `docs/pruebas/resultados.csv`; y la guía de reconstrucción en `docs/implementacion/GUIA-REPRODUCCION-LABORATORIO.md`.

P19 demuestra documentación, exportación y persistencia del escenario original, **no** una segunda reconstrucción independiente realizada por un tercero. Git es un complemento documental: las evidencias originales y las VM se custodian de forma privada. El tribunal necesitará acceso al material que efectivamente se cite, mediante anexo legible o entrega privada autorizada.

## Estado administrativo

**Campaña experimental cerrada. Documentación de repositorio corregida con limitaciones explícitas.** El cierre de la memoria WORD/Anexos A-D y la incorporación física de capturas siguen siendo una tarea del documento entregable, distinta del cierre de Git. No se publican capturas de forma automática; el inventario de ZIP no sustituye a la inspección completa de todos los archivos antes de una eventual divulgación.
