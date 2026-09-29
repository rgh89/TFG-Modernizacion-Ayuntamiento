# Planificación del laboratorio

## Estado actual — 29/09/2026

### Completado
- [x] OPNsense operativo con WAN en em0, administración temporal en em1 y trunk en em2.
- [x] Nueve VLAN creadas/asignadas en OPNsense: 10,20,30,40,50,60,70,80,90.
- [x] Mapeo real de vNIC de AOS-CX identificado y validado.
- [x] SW-CPD Adapter 2 / 1/1/1 configurado como trunk 802.1Q.
- [x] Gestión OOB del AOS-CX por mgmt/VMnet1; GUI accesible.
- [x] VLAN29 temporal eliminada.
- [x] VLAN70 GESTION validada: SW-CPD 192.168.70.10 <-> OPNsense 192.168.70.1.
- [x] VLAN30 PLANTA_2 validada desde PC hasta OPNsense.
- [x] SVI temporal 192.168.30.2 retirada del switch.
- [x] VLAN80 WIFI_CORP validada a nivel L2.
- [x] Kea DHCPv4 habilitado en VLAN80 y VLAN90.
- [x] Pool VLAN80: 192.168.80.50-200.
- [x] Pool VLAN90: 192.168.90.50-200.
- [x] Cliente VLAN80 recibe 192.168.80.50 por DHCP.
- [x] Alias IMPRESORAS creado.
- [x] Alias REDES_INTERNAS creado.
- [x] Reglas WIFI_CORP creadas: DNS corporativo, SMB y TCP/9100 a impresoras.

### Siguiente sesión — prioridad alta
- [ ] Completar WIFI_CORP: Block -> REDES_INTERNAS y Pass -> Internet, en ese orden.
- [ ] Probar WIFI_CORP: gateway, DNS, SMB, impresión, bloqueo GESTION/otras VLAN e Internet.
- [ ] Crear un puerto access/cliente de prueba para VLAN90 WIFI_PUBLICA.
- [ ] Validar DHCP VLAN90.
- [ ] Crear reglas WIFI_PUBLICA: bloquear REDES_INTERNAS y permitir Internet.
- [ ] Validar que WIFI_PUBLICA no llega a DC, FS, impresoras, GESTION ni VLAN de usuarios.

### Después
- [ ] Crear alias INFORMATICA_ADMIN = 192.168.30.10 y 192.168.30.11.
- [ ] Completar reglas definitivas de VLAN30.
- [ ] Implementar/validar VLAN10 PLANTA_BAJA.
- [ ] Implementar/validar VLAN20 PLANTA_1.
- [ ] Implementar/validar VLAN40 POLICIA.
- [ ] Desplegar/validar VLAN50 SERVIDORES con SRV-DC01 y SRV-FS01.
- [ ] Desplegar/validar VLAN60 IMPRESORAS.
- [ ] Completar política definitiva VLAN70 GESTION.
- [ ] Revisar restricciones de tráfico iniciado desde SERVIDORES e IMPRESORAS.
- [ ] Retirar reglas temporales ICMP cuando ya no sean necesarias.
- [ ] Revisar reglas LAN/VMnet1 como infraestructura auxiliar, separándolas de la política municipal.
- [ ] Ejecutar batería P01-P19 y guardar resultados/evidencias.
- [ ] Capturas finales de topología, interfaces, VLAN, trunk, reglas, DHCP, logs y pruebas.
- [ ] Actualizar capítulos de metodología, experimentos/resultados, discusión, reproducibilidad y anexos.
- [ ] Dimensionar appliance x86 OPNsense para propuesta de producción y completar presupuesto sin inventar modelo/precio.

## Punto exacto para retomar
Retomar en **Cortafuegos -> Reglas -> WIFI_CORP**. Las tres excepciones específicas (DNS, SMB, impresión) están creadas. Crear debajo:
1. Block WIFI_CORP net -> REDES_INTERNAS.
2. Pass WIFI_CORP net -> any.

Después ejecutar pruebas antes de pasar a VLAN90.

## Criterio de avance
No desplegar todas las VLAN de golpe. Completar una VLAN, validar permisos y bloqueos, registrar el resultado y solo entonces continuar con la siguiente. Esto mantiene el laboratorio diagnosticable y genera evidencias reproducibles para el TFG.
