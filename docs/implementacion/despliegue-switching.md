# Despliegue de switching

## Estado

**En curso.**

Se ha desplegado `SW-CPD` utilizando AOS-CX Switch Simulator 10.18.0001.

## Objetivos de implementación

1. Identificar el mapeo de interfaces virtuales.
2. Configurar las VLAN necesarias.
3. Establecer el trunk 802.1Q entre FortiGate y SW-CPD.
4. Validar inicialmente VLAN 10 y VLAN 50.
5. Incorporar progresivamente el resto de VLAN.
6. Reproducir enlaces representativos hacia switches de acceso.
7. Verificar propagación de VLAN y conectividad esperada.

## Estado actual

- AOS-CX importado y arrancado correctamente.
- Acceso a consola verificado.
- Versión del simulador comprobada.
- Interfaz de datos conectada al segmento `TFG-TRUNK`.
- Identificación del puerto AOS-CX correspondiente al adaptador VMware: pendiente.

Las configuraciones verificadas se almacenarán de forma sanitizada en `configs/aos-cx/`.
