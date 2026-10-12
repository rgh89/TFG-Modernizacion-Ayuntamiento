# Linux

Servicios Linux representativos desplegados y validados en el laboratorio.

## SRV-FS01

- Debian 13.
- IP: `192.168.50.11/24`.
- Samba integrado en `aytoriesgosa.local`.
- `smbd` activo.
- `net ads testjoin`: `Join is OK`.
- Permisos funcionales validados en P08-P10.

## SRV-WEB01

- Debian 13.
- IP: `192.168.100.10/24`.
- Apache activo.
- TCP/80 y TCP/443 en escucha.
- Utilizado para P11, P12, P14-P16.

## PRN-01

- Debian 13.
- IP: `192.168.60.10/24`.
- CUPS activo.
- TCP/631 en escucha.
- Impresión IPP validada en P13.

Este directorio solo debe contener fragmentos de configuración reproducibles y saneados. No se publican credenciales, claves privadas ni ficheros de sistema con secretos.
