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

## 7.4 Pruebas pendientes

La batería P01-P19 se ejecutará de forma sistemática al cerrar las reglas definitivas. También quedan pendientes:
- handshake y validación funcional de WireGuard;
- acceso SMB del usuario VPN y bloqueo del resto de redes internas;
- cierre de WIFI_CORP/WIFI_PUBLICA;
- pruebas representativas de impresión;
- pruebas finales de permisos Samba;
- resolución o decisión definitiva sobre DNS de DMZ;
- HTTPS/publicación controlada del servicio web;
- limpieza de reglas TEMP;
- capturas Wireshark en pruebas donde aporten evidencia adicional.

Los resultados agregados se calcularán únicamente a partir de pruebas realmente ejecutadas.
