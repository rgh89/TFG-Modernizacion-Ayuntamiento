# SRV-DC01 — Windows Server

## Objetivo
Servidor auxiliar que reproduce los servicios preexistentes de Active Directory Domain Services y DNS necesarios para validar comunicaciones del laboratorio. La administración avanzada de AD no forma parte del TFG.

## Recursos iniciales
- Windows Server 2022 Evaluation con Desktop Experience.
- 2 vCPU.
- 4 GB RAM.
- 60 GB de disco.
- 1 NIC de datos.

## Configuración final prevista
- Hostname: `SRV-DC01`.
- VLAN: 50 SERVIDORES.
- IP: `192.168.50.10/24`.
- Gateway: `192.168.50.1`.
- DNS: el propio servidor una vez configurado el servicio.

## Pasos
1. Crear la VM y montar la ISO oficial de Windows Server.
2. Instalar Windows Server con Desktop Experience.
3. Instalar VMware Tools.
4. Aplicar nombre `SRV-DC01`.
5. Conectar la NIC al segmento que represente VLAN50.
6. Configurar IP fija, gateway y DNS.
7. Instalar el rol AD DS.
8. Instalar/configurar DNS junto con el dominio de laboratorio.
9. Promover el servidor a controlador de dominio.
10. Reiniciar y comprobar AD DS/DNS.
11. Crear únicamente los usuarios/objetos mínimos necesarios para las pruebas.
12. Verificar resolución DNS desde clientes autorizados.
13. No desarrollar GPO complejas, migraciones ni administración avanzada fuera del alcance.

## Validación
- Responde en `192.168.50.10`.
- DNS funciona desde segmentos autorizados.
- Accesos no autorizados quedan bloqueados por OPNsense según la matriz.
