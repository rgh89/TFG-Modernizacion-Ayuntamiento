# Despliegue de OPNsense

## Estado

**Plataforma seleccionada para el firewall del laboratorio.**

OPNsense Community Edition sustituye a FortiGate-VM como firewall principal para poder reproducir sin las restricciones de la licencia de evaluación la matriz completa de comunicaciones del proyecto.

## Descarga oficial

- Portal oficial: https://opnsense.org/
- Descarga: https://opnsense.org/download/
- Arquitectura de laboratorio: `amd64`.
- Imagen para VMware: `dvd` (ISO).

La versión exacta instalada se registrará cuando finalice el despliegue.

## Máquina virtual FW-CPD

Configuración inicial prevista:
- 2 vCPU.
- 4 GB RAM.
- 20 GB de disco.
- NIC 1: VMnet8 — WAN.
- NIC de datos `em2`: LAN Segment `TRUNK-FW-SWCPD` — enlace 802.1Q hacia SW-CPD.

La configuración podrá ajustarse si las pruebas justifican otros recursos.

## Implementación prevista

1. Instalar OPNsense y asignar WAN/LAN.
2. Verificar salida a Internet y acceso administrativo.
3. Configurar el enlace hacia SW-CPD.
4. Crear inicialmente VLAN10 y VLAN50.
5. Comprobar conectividad básica y routing.
6. Incorporar VLAN20, 30, 40, 60, 70, 80 y 90.
7. Configurar DHCP únicamente para WIFI_CORP y WIFI_INVITADOS.
8. Crear aliases para redes, servidores, impresoras y equipos de Informática.
9. Traducir la matriz de comunicaciones a reglas de firewall, con denegación por defecto.
10. Configurar NAT para los segmentos autorizados.
11. Activar logging en las reglas relevantes.
12. Ejecutar P01-P19 y asociar evidencias a los resultados.

## Implantación física propuesta

Para una implantación real se contempla un servidor o appliance x86 dedicado para ejecutar OPNsense. El equipo dispondrá de interfaces físicas independientes para WAN y LAN/trunk y se dimensionará antes de cerrar el presupuesto.

El firewall no se alojará en el mismo servidor físico que concentra los servicios corporativos internos, evitando introducir una dependencia innecesaria entre el perímetro de seguridad y las cargas de servidor.

## Reglas y trazabilidad

Las reglas no se crearán de forma improvisada. Cada permiso o bloqueo deberá corresponder a una necesidad de la matriz de comunicaciones y, cuando proceda, a una prueba P01-P19.

Las configuraciones publicadas en GitHub estarán sanitizadas y no contendrán contraseñas, claves, secretos ni copias de configuración con credenciales.
