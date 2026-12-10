# Guía de revisión para el director del TFG

**Trabajo:** Modernización tecnológica de un Ayuntamiento  
**Modalidad:** B — Investigación aplicada, Ingeniería Informática (Mundae)  
**Repositorio:** [TFG-Modernizacion-Ayuntamiento](https://github.com/rgh89/TFG-Modernizacion-Ayuntamiento)

## 1. Qué se ha realizado

Se ha diseñado, implementado y validado en un **laboratorio virtualizado** una arquitectura de red para un escenario municipal representativo (no una red municipal real medida). Se han integrado segmentación mediante VLAN y enlaces 802.1Q, enrutamiento y políticas con OPNsense, switches virtuales Aruba AOS-CX, servicios AD/DNS y Samba, segmentación lógica de Wi-Fi corporativa/invitados, DMZ, WireGuard y doble WAN con *failover/failback*.

## 2. Cómo revisar el trabajo

| Bloque | Archivo de referencia |
|---|---|
| Diseño, VLAN, direccionamiento y matriz de comunicaciones | [docs/arquitectura/](arquitectura/) |
| Reconstrucción del laboratorio | [Guía de reproducción](implementacion/GUIA-REPRODUCCION-LABORATORIO.md) |
| Condiciones y procedimientos de prueba | [Plan P01–P19](pruebas/plan-pruebas.md) |
| Dataset: resultados estructurados | [resultados.csv](pruebas/resultados.csv) |
| Alcance y límites experimentales | [README de pruebas](pruebas/README.md) |
| Trazabilidad de las evidencias | [Registro de evidencias](evidencias/registro-evidencias.md) |
| Nombres y hashes de 23 capturas seleccionadas | [Manifiesto de origen](evidencias/MANIFIESTO-ORIGEN-2026.md) |
| Comprobaciones automáticas de coherencia | [Scripts de validación](../scripts/README.md) |
| Preparación de defensa | [Guía de defensa](defensa/README.md) |

La **memoria Word/PDF oficial** se entrega o comparte **por el canal académico**, no debe confundirse con los borradores históricos de `docs/memoria/`. Las principales capturas que respaldan los ensayos figuran en el **anexo A de la memoria**. El manifiesto de Git solo registra identidad y huella de las capturas originales custodiadas fuera del repositorio; **no** constituye una descarga de las imágenes.

## 3. Resultados y limitaciones

**19 pruebas:** P01–P15 PASS; P16 PARCIAL; P17–P19 PASS. P01/P19 aportan soporte experimental y documental, sin hipótesis propia.

- **P12:** una prueba TCP negativa demuestra que no se estableció la conexión; sin registros correlacionados no determina por sí sola el motivo del rechazo.
- **P15:** TCP/443 hacia WEB01 no prueba por sí solo un intercambio TLS/HTTPS completo.
- **P16:** funcionaron los servicios locales y se evaluó el aislamiento de la DMZ, pero no se verificó la publicación HTTPS externa extremo a extremo ni la ejecución efectiva del DNAT; **PARCIAL**.
- **P18:** *failover* y *failback* WAN observados; sin métricas reproducibles de tiempo ni garantía de alta disponibilidad integral.
- **P19:** inventario y copia/persistencia de configuraciones; no se ejecutó una restauración completa desde cero.
- **Wi-Fi:** segmentación lógica y control de accesos, sin ensayos radioeléctricos.
- **ENS:** el TFG no acredita una evaluación completa de conformidad normativa.

## 4. Comprobación reproducible

Con Python 3 instalado, desde la raíz del repositorio:

```bash
python scripts/validar_campana.py
```

El comando comprueba la estructura del CSV, la presencia de P01–P19, sus estados y algunas advertencias de interpretación. **No sustituye la observación directa del laboratorio ni acredita por sí solo la causa de los bloqueos.**

## 5. Seguridad, custodia y límites de distribución

No se distribuyen discos VM/OVA, ISO, XML originales completos de OPNsense, claves WireGuard ni hashes administrativos potencialmente sensibles. Se dispone de un ZIP original de evidencia custodiado fuera de GitHub. Si el director o tribunal necesita los originales, se proporcionará una selección revisada y con acceso controlado.

**Licencia:** [MIT](../LICENSE) para materiales originales incluidos bajo su alcance, con precisiones en [LICENSING.md](../LICENSING.md). La memoria entregada académicamente es un documento separado.

**Contacto y correcciones:** las observaciones del tutor se incorporarán antes del depósito definitivo. El estado actual del repositorio corresponde a la revisión preparatoria para evaluación, sin afirmar que el laboratorio se haya restaurado de cero.
