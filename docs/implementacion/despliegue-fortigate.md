# Despliegue de FortiGate

## Estado

**Preparación inicial.**

Se ha importado FortiGate-VM con FortiOS 7.6.7 en VMware Workstation.

## Conectividad prevista

- `port1`: WAN mediante VMnet8 (NAT).
- `port2`: enlace hacia SW-CPD mediante `TFG-TRUNK`.
- Las VLAN de la arquitectura se transportarán etiquetadas sobre el enlace troncal.

## Fases previstas

1. Comprobar interfaces y acceso administrativo.
2. Establecer el enlace con SW-CPD.
3. Crear inicialmente las interfaces VLAN 10 y 50.
4. Verificar routing y conectividad básica.
5. Incorporar el resto de VLAN.
6. Configurar DHCP para WIFI_CORP y WIFI_INVITADOS.
7. Aplicar la matriz de políticas inter-VLAN.
8. Configurar NAT para acceso a Internet.
9. Obtener evidencias y registros de comunicaciones permitidas y bloqueadas.

Las configuraciones publicadas en GitHub serán sanitizadas y no contendrán contraseñas, claves, licencias ni secretos.
