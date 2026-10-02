# Comandos útiles del laboratorio

> Chuleta operativa del TFG. Recoge comandos realmente utilizados o directamente aplicables al entorno actual. Se irá ampliando conforme avance la implementación.
>
> **Importante:** antes de ejecutar cambios, comprobar interfaz, VLAN e IP. En AOS-CX, la configuración efectiva se valida con `show running-config`; no confiar únicamente en lo mostrado por la GUI.

## 1. Aruba AOS-CX

### Entrar en configuración
```text
configure terminal
```

### Guardar cambios
```text
write memory
```

### Ver interfaces
```text
show interface
show interface mgmt
```

### Ver configuración efectiva de un puerto
```text
show running-config interface 1/1/1
show running-config interface 1/1/2
show running-config interface 1/1/3
```

Uso: confirmar si un puerto está realmente como access/trunk y detectar diferencias entre GUI y running-config.

### Ver VLAN
```text
show vlan
show vlan 30
show vlan 70
show vlan 80
```

### Ver tabla MAC
```text
show mac-address-table
show mac-address-table vlan 30
show mac-address-table vlan 80
```

Uso: comprobar por qué puerto está entrando realmente un equipo.

### Ver ARP
```text
show arp
```

Uso: comprobar resolución IP↔MAC y confirmar alcance hasta OPNsense/cliente.

### Probar conectividad desde el switch
```text
ping 192.168.70.1
ping 192.168.30.1
```

### Configurar puerto ACCESS
Ejemplo real utilizado para WIFI_CORP / VLAN80:
```text
configure terminal
interface 1/1/3
no vlan trunk native 70 tag
no vlan trunk allowed 1,10,20,30,40,50,60,70,80,90
vlan access 80
description ACCESS WIFI_CORP VLAN80
exit
write memory
```

### Configurar trunk hacia OPNsense
Modelo actual:
```text
configure terminal
interface 1/1/1
no shutdown
no routing
vlan trunk native 70 tag
vlan trunk allowed 1,10,20,30,40,50,60,70,80,90
description TRUNK OPNsense
exit
write memory
```

Nota: `native 70 tag` mantiene VLAN70 etiquetada; es necesario porque OPNsense la recibe mediante subinterfaz VLAN sobre em2.

### Configurar SVI de gestión VLAN70
```text
configure terminal
interface vlan 70
ip address 192.168.70.10/24
exit
write memory
```

### Eliminar una SVI/IP temporal
Ejemplo usado durante diagnóstico:
```text
configure terminal
interface vlan 30
no ip address
exit
write memory
```

### Eliminar una VLAN no utilizada
Ejemplo usado para retirar VLAN29:
```text
configure terminal
no interface vlan 29
no vlan 29
write memory
```

## 2. OPNsense

La configuración ordinaria de OPNsense se está realizando principalmente desde la GUI. Los comandos de consola se reservan para diagnóstico y evidencia.

### Ver interfaces en consola
```sh
ifconfig
```

### Captura de tráfico
Ejemplo para observar tráfico sobre la interfaz física trunk:
```sh
tcpdump -eni em2
```

Filtrar ICMP:
```sh
tcpdump -eni em2 icmp
```

Filtrar una VLAN concreta:
```sh
tcpdump -eni em2 vlan 70
```

Uso: demostrar que el tráfico 802.1Q llega realmente al firewall y comprobar etiquetas VLAN.

### Estado actual relevante
- `em0`: WAN / VMnet8
- `em1`: LAN auxiliar / VMnet1
- `em2`: trunk 802.1Q hacia SW-CPD, sin IP propia
- VLAN 10/20/30/40/50/60/70/80/90: subinterfaces sobre em2

No modificar este mapeo sin una razón técnica comprobada.

## 3. Windows — clientes de prueba

### Ver configuración IP completa
```bat
ipconfig /all
```

Uso: verificar IP, máscara, gateway, DNS y concesión DHCP.

### Liberar y renovar DHCP
```bat
ipconfig /release
ipconfig /renew
```

### Vaciar caché DNS
```bat
ipconfig /flushdns
```

### Probar conectividad
```bat
ping 192.168.80.1
ping 192.168.50.10
ping 192.168.70.1
```

Interpretar el resultado según la política: un ping fallido puede ser un bloqueo intencionado de firewall, no necesariamente un fallo de red.

### Ver tabla ARP
```bat
arp -a
```

### Ver rutas
```bat
route print
```

### Probar DNS
```bat
nslookup
nslookup nombre-servidor 192.168.50.10
```

### Probar puertos TCP con PowerShell
SMB:
```powershell
Test-NetConnection 192.168.50.11 -Port 445
```

Impresión RAW/JetDirect:
```powershell
Test-NetConnection 192.168.60.10 -Port 9100
```

HTTPS de gestión:
```powershell
Test-NetConnection 192.168.70.10 -Port 443
```

Uso: mucho más útil que `ping` para validar las reglas P01-P19, porque comprueba el servicio/puerto que realmente queremos permitir o bloquear.

### Ver conexiones activas
```bat
netstat -ano
```

### Trazar recorrido IP
```bat
tracert 192.168.50.10
```

## 4. Secuencia rápida de diagnóstico

Cuando algo no funcione, evitar cambiar varias cosas a la vez:

1. Windows: `ipconfig /all`.
2. Windows: `arp -a` y prueba al gateway.
3. AOS-CX: `show mac-address-table vlan X`.
4. AOS-CX: `show running-config interface 1/1/X`.
5. AOS-CX: `show arp`.
6. OPNsense: comprobar interfaz VLAN y reglas.
7. Si sigue sin estar claro: `tcpdump -eni em2`.
8. Para servicios: `Test-NetConnection IP -Port PUERTO`.

Pregunta guía: **¿hasta qué punto del recorrido está llegando el paquete?**

```text
Equipo → LAN Segment → puerto ACCESS → VLAN → switch → trunk 802.1Q
       → em2 → interfaz VLAN OPNsense → regla firewall → destino
```

## 5. Comandos especialmente útiles para evidencias del TFG

Para las capturas y anexos finales priorizar:
- `show vlan`
- `show running-config interface ...`
- `show mac-address-table vlan ...`
- `show arp`
- `ipconfig /all`
- `Test-NetConnection ... -Port ...`
- `tcpdump -eni em2 vlan ...`

No recopilar solo pruebas positivas. También conservar evidencias de tráfico que **debe ser bloqueado**, especialmente WIFI_PUBLICA→redes internas y usuario normal→GESTION. Estas evidencias serán útiles para el TFG actual y como material reutilizable para el posterior trabajo de Ciberseguridad.


## 6. Debian — SRV-FS01

### Red y rutas
```sh
ip addr
ip route
cat /etc/resolv.conf
```

Valores esperados:
- IP 192.168.50.11/24;
- gateway 192.168.50.1;
- DNS 192.168.50.10;
- dominio de búsqueda aytoriesgosa.local.

### Comprobar integración con Active Directory
```sh
realm list
id usuario@aytoriesgosa.local
getent group
```

Uso: confirmar que el servidor continúa unido al dominio y que SSSD resuelve identidades y grupos antes de diagnosticar Samba.

### Samba
```sh
systemctl status smbd
testparm
```

Ejecutar `testparm` antes de reiniciar Samba después de modificar `/etc/samba/smb.conf`.

### SSH y administración
```sh
systemctl status ssh
id adminit
groups adminit
```

Si `sudo` no está instalado o `adminit` todavía no pertenece al grupo administrativo:
```sh
apt install sudo -y
usermod -aG sudo adminit
```

Cerrar y volver a abrir la sesión SSH después de modificar los grupos. No habilitar acceso SSH directo como root para el procedimiento normal del laboratorio.

Desde PC-IT se utiliza PuTTY como cliente SSH. Fuente oficial:
https://www.chiark.greenend.org.uk/~sgtatham/putty/

### Permisos de carpetas
Ejemplo ya aplicado al recurso de Urbanismo:
```sh
chown root:"urbanismo@aytoriesgosa.local" /srv/ayuntamiento/urbanismo
chmod 2770 /srv/ayuntamiento/urbanismo
ls -ld /srv/ayuntamiento/urbanismo
```

El bit setgid del directorio permite que los nuevos elementos hereden el grupo del recurso. Antes de copiar comandos para otros departamentos debe comprobarse con `getent group` o `id` el nombre exacto que Debian reconoce para cada grupo del dominio.
