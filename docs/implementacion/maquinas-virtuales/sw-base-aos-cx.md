# SW base — AOS-CX Switch Simulator

## Objetivo
Procedimiento base para desplegar un switch virtual AOS-CX. Una vez validado, podrá clonarse y adaptarse como SW-CPD, SW-PBJ, SW-P1 y SW-P2.

## Recursos
- AOS-CX Switch Simulator 10.18.0001.
- 2 vCPU.
- 4 GB RAM.
- Adaptadores según función: uno de datos y, durante el montaje, uno temporal de administración si resulta necesario.

## Pasos
1. Importar la OVA oficial de AOS-CX en VMware.
2. Nombrar la VM según su función.
3. Comprobar recursos y adaptadores antes del primer arranque.
4. Arrancar y acceder a consola.
5. Cambiar hostname.
6. Habilitar las interfaces necesarias con `no shutdown`.
7. Configurar acceso administrativo temporal por VMnet1 si se necesita durante el montaje.
8. Habilitar HTTPS en la VRF correspondiente si se utilizará Web UI.
9. Crear las VLAN que necesite el switch.
10. Configurar puertos de acceso.
11. Configurar el uplink como trunk 802.1Q y limitar las VLAN transportadas según la topología.
12. Asignar posteriormente la IP definitiva de gestión en VLAN70.
13. Verificar con comandos de estado VLAN, interfaces y trunk.
14. Guardar/exportar una copia sanitizada de la configuración.
15. Ejecutar las pruebas de switching correspondientes.

## Particularización
- SW-CPD: distribución y trunks hacia firewall y switches de planta.
- SW-PBJ: VLAN10, 40, 60, 70, 80 y 90.
- SW-P1: VLAN20, 60, 70, 80 y 90.
- SW-P2: VLAN30, 60, 70, 80 y 90.

## Precaución al clonar
Antes de encender simultáneamente varios clones, cambiar hostname e IP de gestión para evitar duplicidades. VLAN29/VMnet1, si se utiliza, es únicamente administración temporal de laboratorio y no forma parte del diseño municipal definitivo.
