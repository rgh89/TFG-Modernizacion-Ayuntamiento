# FW-CPD — OPNsense

## Función

Firewall principal del laboratorio, gateway de las VLAN y punto de aplicación de las reglas derivadas de la matriz de comunicaciones.

## Plataforma

- Hipervisor: VMware Workstation Pro.
- Sistema: OPNsense Community Edition.
- Arquitectura: amd64.
- Medio de instalación: imagen DVD/ISO oficial.
- Descarga: https://opnsense.org/download/

## Recursos iniciales

- 2 vCPU.
- 4 GB RAM.
- 20 GB de disco.
- NIC 1: VMnet8 — WAN.
- NIC 2: TFG-TRUNK — LAN/trunk hacia SW-CPD.

## Instalación

1. Crear la VM y montar la ISO oficial.
2. Arrancar desde la ISO.
3. Ejecutar el instalador de OPNsense.
4. Instalar en el disco virtual de 20 GB utilizando la opción de sistema de archivos seleccionada durante el despliegue.
5. Finalizar la instalación, apagar/reiniciar y desmontar la ISO para arrancar desde disco.
6. Asignar las interfaces WAN y LAN verificando su correspondencia con las NIC de VMware.
7. Comprobar acceso a la consola, conectividad WAN y administración web.
8. Configurar posteriormente las VLAN sobre la interfaz LAN/trunk.

## Configuración lógica prevista

- WAN: VMnet8 / NAT del laboratorio.
- LAN/trunk: TFG-TRUNK hacia SW-CPD.
- VLAN: 10, 20, 30, 40, 50, 60, 70, 80 y 90.
- DHCP: únicamente WIFI_CORP (VLAN80) y WIFI_INVITADOS (VLAN90).
- Política inter-VLAN: denegación por defecto y permisos explícitos según matriz.

## Estado

Instalación en curso. Los nombres exactos de interfaces, versión instalada y parámetros definitivos se completarán después de verificar el primer arranque.
