# SRV-FS01 — Debian / Samba

## Objetivo
Servidor auxiliar Linux utilizado para validar acceso SMB, integración con Active Directory y políticas de mínimo privilegio entre segmentos.

## Configuración final
- Hostname: `SRV-FS01`.
- VLAN: 50 SERVIDORES.
- IP: `192.168.50.11/24`.
- Gateway: `192.168.50.1`.
- DNS: `192.168.50.10`.
- Debian sin entorno gráfico.
- SSH para administración.
- Samba integrado con el dominio `aytoriesgosa.local`.

## Implementación
El servidor fue unido al dominio mediante las herramientas de integración empleadas en el laboratorio y permite resolver identidades de Active Directory. Se configuraron recursos compartidos y permisos diferenciados para disponer de servicios reales sobre los que comprobar accesos autorizados y denegados.

Durante la validación de WireGuard se detectó que la configuración persistente contenía erróneamente el gateway 192.168.50.10. Una ruta temporal permitió confirmar el diagnóstico y posteriormente se corrigió `/etc/network/interfaces` a 192.168.50.1. Tras la corrección, el acceso TCP/445 autorizado desde el cliente VPN funcionó correctamente.

## Alcance
No se pretende construir un servidor de ficheros de producción completo. Su función es proporcionar un destino real y reproducible para evaluar segmentación, permisos y política de firewall.
