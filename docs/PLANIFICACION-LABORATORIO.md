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


## Estado actualizado — 02/10/2026

La planificación inicial de 29/09 se conserva como histórico. Desde entonces se han completado hitos que figuraban como pendientes.

### Completado desde la planificación inicial
- [x] SW-PB, SW-P1 y SW-P2 desplegados y configurados.
- [x] Trunks inter-switch funcionales y restringidos a las VLAN necesarias.
- [x] VLAN cableadas representativas con clientes y gateways validados.
- [x] VLAN50 operativa para servidores conectados directamente a SW-CPD.
- [x] SRV-DC01 desplegado con Windows Server 2022, AD DS y DNS.
- [x] Dominio aytoriesgosa.local creado.
- [x] OU y grupos departamentales representativos creados.
- [x] Zona DNS inversa y PTR de SRV-DC01 configurados.
- [x] SRV-FS01 desplegado con Debian y Samba.
- [x] SRV-FS01 unido al dominio mediante realmd/SSSD.
- [x] Resolución de usuarios/grupos de AD desde Debian validada.
- [x] Estructura de carpetas municipales creada.
- [x] Permisos Linux por grupos de dominio aplicados a las carpetas.
- [x] Cuenta local adminit creada para administración SSH.
- [x] Regla Floating ICMP temporal utilizada para validar conectividad general.

### Prioridad inmediata
- [ ] Confirmar sudo para adminit y administración por PuTTY desde PC-IT.
- [ ] Terminar configuración de Samba y validar recursos compartidos.
- [ ] Probar acceso permitido y denegado con usuarios/grupos del dominio.
- [ ] Unir/validar los clientes Windows representativos en el dominio.
- [ ] Incorporar los puertos necesarios de Active Directory a la política de OPNsense sin abrir VLAN50 de forma general.
- [ ] Completar y validar reglas definitivas de todas las VLAN.
- [ ] Validar WIFI_PUBLICA: DHCP, Internet y aislamiento total de redes internas.
- [ ] Validar impresión representativa en VLAN60.
- [ ] Configurar PC-IT con RSAT y limitar RDP/SSH/gestión al origen administrativo autorizado.
- [ ] Retirar reglas ICMP/TEMP antes de las pruebas finales.
- [ ] Ejecutar P01-P19 y recopilar capturas, logs y resultados.

### Cierre y documentación
- [ ] Reinicio completo de VMs y verificación de persistencia.
- [ ] Comprobar `write memory` en los AOS-CX antes del apagado.
- [ ] Incorporar NetBox como inventario/documentación del CPD.
- [ ] Valorar representación auxiliar en Packet Tracer; GNS3 solo si aporta una función adicional.
- [ ] Actualizar memoria, anexos y defensa con evidencias finales.
- [ ] Conservar snapshot/copia del laboratorio final como escenario base del futuro TFG de Ciberseguridad.

### Punto actual para retomar
Retomar en **SRV-FS01**: verificar `adminit` + sudo y acceso SSH desde PC-IT. A continuación cerrar Samba y sus pruebas de autorización. Después pasar a la matriz definitiva de reglas OPNsense.


## Punto de traspaso — 06/10/2026

Antes de continuar con dominio, Wi-Fi, impresoras o política final de firewall, cerrar la incidencia de gestión de **SW-PB (192.168.70.11)**.

### Confirmado
- [x] PC-IT-01: 192.168.30.10/24, gateway 192.168.30.1.
- [x] VLAN30 llega a OPNsense; ARP del gateway correcto.
- [x] Regla específica PC-IT -> GESTION para puertos de administración creada.
- [x] Regla ICMP específica PC-IT -> GESTION creada para diagnóstico.
- [x] OPNsense registra y permite PC-IT -> SW-CPD por VLAN70.
- [x] SW-CPD dispone de ruta por defecto 0.0.0.0/0 vía 192.168.70.1.
- [x] HTTPS de SW-CPD accesible desde OPNsense por TCP/443.
- [x] SW-P1 y SW-P2 accesibles por VLAN70.
- [x] SW-PB tiene 192.168.70.11/24, ruta por defecto, SVI up/up, trunk up y HTTPS habilitado.
- [x] SW-PB aprende por ARP a OPNsense 192.168.70.1.
- [ ] SW-PB accesible desde SW-CPD/OPNsense/PC-IT: **NO**.

### Próximas pruebas, en este orden
- [ ] `show spanning-tree` en SW-PB y comparar `1/1/1` con SW-P1.
- [ ] Forzar tráfico 70.11 -> 70.1 y comparar ARP/MAC en PB y CPD.
- [ ] Capturar VLAN70/ARP en OPNsense mientras PB genera tráfico.
- [ ] Revisar VMware/LAN Segment CPD-PB solo si las pruebas anteriores apuntan al enlace virtual.
- [ ] Cuando PB responda, validar HTTPS/443 de los cuatro switches desde PC-IT.
- [ ] Probar desde un PC no administrativo que la gestión VLAN70 queda bloqueada.
- [ ] Retirar o ajustar reglas ICMP de diagnóstico antes de P01-P19.

El detalle técnico y las evidencias observadas están en `docs/implementacion/estado-laboratorio-2026-09-29.md`, sección **Actualización — 06/10/2026: gestión VLAN70 y diagnóstico de SW-PB**.


## Estado de cierre de implementación — 08/10/2026

Las secciones anteriores se conservan como bitácora histórica y no representan el estado pendiente actual.

### Implementación cerrada
- [x] Switching y trunks definitivos.
- [x] VLAN 10,20,30,40,50,60,70,80,90 y 100.
- [x] Gestión VLAN70.
- [x] AD/DNS y RPC dinámico.
- [x] Samba e integración de SRV-FS01 con AD.
- [x] Impresión representativa en VLAN60.
- [x] WIFI_CORP y WIFI_PUBLICA.
- [x] DMZ y SRV-WEB01.
- [x] DNS de DMZ mediante Unbound.
- [x] HTTP/HTTPS hacia SRV-WEB01.
- [x] WireGuard y política de mínimo privilegio.
- [x] Doble WAN, failover y failback.
- [x] Revisión final de reglas/hardening del alcance.
- [x] Configuraciones de switching guardadas.
- [x] Incidencia transitoria de SW-PB cerrada sin atribuir una causa no demostrada.

### Decisiones de alcance
- NetBox no se implantará en este TFG. Se reserva como posible evolución del TFG de Ciberseguridad.
- Packet Tracer/GNS3 no son necesarios para la validación final, dado que el laboratorio VMware+AOS-CX+OPNsense reproduce el escenario experimental.
- FortiGate permanece únicamente como antecedente de la decisión tecnológica.

### Fase actual
1. Ejecutar/cerrar P01-P19.
2. Recoger y normalizar evidencias.
3. Completar `docs/pruebas/resultados.csv`.
4. Completar capítulo 7 de la memoria.
5. Desarrollar estado del arte y referencias.
6. Redactar discusión y conclusiones a partir de resultados reales.


## Cierre definitivo de laboratorio — 12/10/2026

La bitácora anterior se conserva como histórico. La implementación y la campaña experimental están cerradas. Resultado consolidado: **P01-P15 PASS, P16 PARCIAL y P17-P19 PASS**. P19 acredita inventario, persistencia y reproducibilidad; no quedan pruebas técnicas obligatorias. La fase siguiente es la redacción y revisión académica de la memoria, discusión, conclusiones, anexos y referencias. El switch de planta baja se denomina definitivamente **SW-PBJ**.
