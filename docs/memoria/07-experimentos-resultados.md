# 7. Experimentos y resultados

> Los resultados se incorporan únicamente cuando han sido observados. Las pruebas P01-P19 continúan pendientes de ejecución sistemática salvo validaciones parciales indicadas expresamente.

## 7.1 Criterio de registro

Para cada prueba se documentará:
- objetivo;
- condiciones iniciales;
- procedimiento;
- resultado esperado;
- resultado observado;
- evidencia asociada;
- cumplimiento e interpretación.

## 7.2 Validaciones técnicas previas a la batería P01-P19

Durante la construcción se han obtenido validaciones funcionales que se conservarán como evidencia y que posteriormente podrán integrarse en la batería formal:

- PC-IT alcanza OPNsense y los cuatro switches por VLAN70.
- RDP desde PC-IT hacia SRV-DC01 y SSH hacia SRV-FS01 funcionaron después de colocar las reglas específicas antes del bloqueo inter-VLAN.
- El cliente de Policía pudo completar el acceso al dominio después de incorporar el rango RPC dinámico `49152:65535`.
- Desde la DMZ, SRV-WEB01 tiene conectividad a Internet y no alcanza los hosts probados de VLAN50 y VLAN70.
- Desde PC-IT se accede por HTTP a Apache en SRV-WEB01 y el servicio SSH solicita autenticación.

Estas comprobaciones no sustituyen las P01-P19 finales ni deben contarse dos veces.

## 7.3 Experimento de continuidad WAN: failover y failback

### Objetivo
Comprobar que la salida a Internet continúa disponible ante la caída de la WAN principal y que, tras su recuperación, el tráfico vuelve automáticamente al enlace prioritario.

### Configuración
El grupo `WAN_FAILOVER` utiliza:
- Tier 1: `WAN_DHCP` (`172.16.250.2`);
- Tier 2: `WAN_BACKUP_DHCP` (`10.99.28.217`);
- nivel de disparo: miembro caído.

WAN_BACKUP utiliza `em3`, obtuvo `10.99.28.218/24` por DHCP y su salida a Internet se verificó previamente mediante ping a `8.8.8.8`.

### Procedimiento y resultado observado
1. Con ambas WAN disponibles, PC-IT navegó por la WAN principal. La IP pública observada fue **2.155.114.153**.
2. Se simuló la caída física de WAN1 desconectando en VMware el adaptador asociado a VMnet8.
3. OPNsense mostró `WAN_DHCP` (Tier 1) caída y `WAN_BACKUP_DHCP` (Tier 2) activa.
4. PC-IT mantuvo acceso a Internet. La IP pública observada pasó a **31.4.242.104**, confirmando el uso de la salida de respaldo.
5. Se reconectó WAN1.
6. OPNsense volvió a mostrar ambos miembros disponibles.
7. La IP pública de PC-IT regresó a **2.155.114.153**, confirmando el failback automático al Tier 1.

### Resultado
**Cumplido.** Se validó continuidad de navegación durante la caída de WAN1 y recuperación automática de la ruta prioritaria cuando WAN1 volvió a estar disponible.

### Evidencia
Se conservarán como evidencia las capturas del grupo `WAN_FAILOVER` con Tier 1 caído/Tier 2 activo y con ambos miembros recuperados, junto con el registro de las IP públicas antes, durante y después de la incidencia.

## 7.4 Validaciones posteriores de implementación

Antes de la campaña formal P01-P19 se completaron además las siguientes validaciones funcionales:

- WireGuard completó handshake y transferencia bidireccional.
- El cliente VPN accedió por SMB a SRV-FS01, manteniéndose bloqueados los accesos probados a gestión y a SRV-DC01.
- El cliente VPN mantuvo salida a Internet por el túnel.
- WIFI_CORP y WIFI_PUBLICA quedaron configuradas con sus políticas de acceso y aislamiento.
- La VLAN60 de impresoras quedó implementada.
- El DNS de SRV-WEB01 mediante Unbound en OPNsense quedó resuelto y validado.
- El acceso corporativo a SRV-WEB01 por HTTP y HTTPS quedó validado.
- La política inter-VLAN mantiene bloqueo por defecto y excepciones explícitas para servicios autorizados.
- La configuración final de switching quedó guardada.

Estas validaciones son resultados reales de implementación, pero la campaña P01-P19 seguirá siendo el marco sistemático para seleccionar evidencias finales y vincularlas con RQ1-RQ3 e H1-H3.

## 7.5 Incidencia de policy-routing hacia DMZ

Tras incorporar el grupo WAN_FAILOVER a la regla de Internet de PLANTA_2, el acceso de PC-IT a SRV-WEB01 dejó de funcionar. Live View mostró que el tráfico destinado a 192.168.100.10 coincidía con la regla de Internet y era forzado hacia WAN.

Se comprobó que la red VLAN100 no estaba incluida en el alias IP_VLAN. Al incorporarla, el tráfico interno pasó a coincidir correctamente con el bloqueo inter-VLAN. Después se añadió una excepción explícita para el acceso web corporativo a SRV-WEB01, posteriormente centralizada mediante una Floating Rule para las redes corporativas autorizadas.

El acceso HTTP y HTTPS desde PC-IT quedó validado. Este incidente demuestra la importancia de excluir destinos internos de las reglas con policy-routing y de mantener completos los aliases usados por la política default-deny.

## 7.6 Campaña formal pendiente

La batería P01-P19 se ejecutará conforme a `docs/evidencias/plan-demostraciones-P01-P19.md`. No se repetirán validaciones previas cuando exista evidencia suficiente; se completarán únicamente las capturas, logs o comprobaciones necesarias para cerrar cada prueba.

Los resultados agregados se calcularán únicamente a partir de pruebas realmente documentadas.
