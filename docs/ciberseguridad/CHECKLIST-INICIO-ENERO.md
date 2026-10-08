# Checklist de inicio — TFG Ciberseguridad

Documento preparado para retomar el proyecto cuando comience formalmente el TFG.

## Antes de modificar el laboratorio
- [ ] Confirmar tutor, línea oficial, plantilla y criterios de evaluación.
- [ ] Confirmar título/tema provisional.
- [ ] Crear snapshot/copia inmutable del estado final de Informática.
- [ ] Exportar configuración de OPNsense.
- [ ] Guardar configuración de switches.
- [ ] Exportar/inventariar configuración relevante de AD/DNS.
- [ ] Guardar configuración Samba y permisos.
- [ ] Implantar NetBox/IPAM solo si queda justificado por el inventario de activos y la metodología.
- [ ] Registrar versiones exactas de software.
- [ ] Verificar que no hay secretos ni datos reales en Git.

## Línea base
- [ ] Ejecutar pruebas funcionales del escenario heredado.
- [ ] Registrar reglas de firewall existentes.
- [ ] Registrar servicios/puertos expuestos.
- [ ] Registrar cuentas y grupos administrativos de prueba.
- [ ] Recoger logs representativos.
- [ ] Ejecutar análisis inicial de vulnerabilidades cuando se seleccione la herramienta.
- [ ] Guardar resultados antes de aplicar hardening.

## Análisis
- [ ] Inventario de activos.
- [ ] Dependencias.
- [ ] Valoración.
- [ ] Amenazas.
- [ ] MAGERIT.
- [ ] Riesgo inicial.
- [ ] ENS/categorización y medidas aplicables dentro del alcance académico.
- [ ] Plan de tratamiento.

## Implementación candidata
- [ ] Auditar y endurecer la DMZ heredada.
- [ ] Revisar SRV-WEB01 y HTTPS/TLS.
- [ ] Revisar reglas WAN/DMZ/LAN y exposición efectiva.
- [ ] Evaluar WireGuard y doble WAN desde la perspectiva de seguridad.
- [ ] Hardening Windows/AD.
- [ ] Hardening Debian/Samba.
- [ ] Hardening OPNsense/red.
- [ ] IDS/IPS.
- [ ] Wazuh/SIEM.
- [ ] Remediación de vulnerabilidades seleccionadas.

## Validación
- [ ] Definir pruebas antes de ejecutarlas.
- [ ] Capturar permitido/bloqueado.
- [ ] Capturar alertas IDS/SIEM.
- [ ] Repetir análisis de vulnerabilidades.
- [ ] Comparar antes/después.
- [ ] Calcular/argumentar riesgo residual.
- [ ] Documentar limitaciones.

## Continuidad
- [ ] Identificar servicios críticos.
- [ ] Dependencias.
- [ ] Backup.
- [ ] Restauración de prueba.
- [ ] RTO/RPO si aplica.
- [ ] DRP.

## Cierre
- [ ] Matriz riesgo → control → prueba → evidencia → resultado.
- [ ] Resultados y discusión.
- [ ] Reproducibilidad.
- [ ] Conclusiones.
- [ ] Trabajo futuro.
- [ ] Anexos técnicos.
