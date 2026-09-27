# SRV-FS01 — Debian / Samba

## Objetivo
Servidor auxiliar Linux que reproduce un servicio corporativo de archivos SMB/Samba para validar acceso entre VLAN y reglas del firewall.

## Recursos iniciales
- Debian Server.
- 1–2 vCPU.
- 2 GB RAM.
- Disco suficiente para SO y datos de prueba.
- Sin entorno gráfico.
- SSH server y utilidades estándar.

## Configuración final prevista
- Hostname: `SRV-FS01`.
- VLAN: 50 SERVIDORES.
- IP: `192.168.50.11/24`.
- Gateway: `192.168.50.1`.
- DNS: `192.168.50.10`.

## Pasos
1. Crear la VM y montar la ISO de Debian.
2. Instalar Debian sin entorno de escritorio.
3. Seleccionar SSH server y utilidades estándar.
4. Establecer hostname `SRV-FS01`.
5. Conectar la NIC al segmento que represente VLAN50.
6. Configurar direccionamiento estático.
7. Actualizar paquetes.
8. Instalar Samba.
9. Crear un recurso compartido sencillo con datos sintéticos.
10. Configurar permisos mínimos necesarios para las pruebas.
11. Reiniciar/recargar servicios y comprobar SMB.
12. Verificar acceso desde clientes autorizados y bloqueo desde segmentos no autorizados.

## Alcance
No se pretende construir un servidor de ficheros de producción completo. Su función es proporcionar un destino real para comprobar la segmentación y las reglas de comunicación.
