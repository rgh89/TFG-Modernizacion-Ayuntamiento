# PC base — Windows 11

## Objetivo
Plantilla de cliente Windows utilizada para crear los puestos representativos del laboratorio.

## Recursos orientativos
- Windows 11.
- 2 vCPU.
- 4 GB RAM, ajustable según recursos del host.
- Disco virtual suficiente para SO y herramientas básicas.
- 1 NIC de datos; una NIC temporal adicional solo cuando sea necesaria para administración durante el montaje.

## Pasos
1. Crear una VM base e instalar Windows 11.
2. Instalar VMware Tools.
3. Aplicar actualizaciones imprescindibles.
4. Mantener la VM base limpia para clonación.
5. Crear clones completos para los puestos representativos.
6. Cambiar hostname en cada clon.
7. Conectar cada cliente al segmento/puerto virtual correspondiente.
8. Configurar IP fija en los clientes cableados.
9. Configurar gateway de su VLAN.
10. Utilizar SRV-DC01 como DNS cuando corresponda.
11. Unir al dominio únicamente si resulta necesario para las pruebas previstas.
12. Instalar herramientas mínimas de diagnóstico si son necesarias.
13. Ejecutar pruebas de conectividad permitida y bloqueada.

## Clientes previstos
| Cliente | VLAN | IP |
|---|---:|---|
| PC-PB-01 | 10 | 192.168.10.10 |
| PC-P1-01 | 20 | 192.168.20.10 |
| PC-IT-01 | 30 | 192.168.30.10 |
| PC-POL-01 | 40 | 192.168.40.10 |

PC-IT-01 será además uno de los equipos autorizados para administración de VLAN70 mediante las reglas específicas de OPNsense.

## Wi-Fi lógico
Un cliente podrá reutilizarse temporalmente para representar WIFI_CORP (VLAN80) y WIFI_INVITADOS (VLAN90). Esta prueba reproduce la asociación lógica a VLAN y las políticas de red, no la capa radioeléctrica.
