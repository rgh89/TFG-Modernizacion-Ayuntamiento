# Packet Tracer y GNS3 — criterio de uso

## Decisión actual

Se utilizará **Cisco Packet Tracer como herramienta auxiliar de representación y reproducibilidad**, una vez cerrado el laboratorio funcional principal.

No sustituirá a VMware + AOS-CX + OPNsense ni se presentará como evidencia de que Packet Tracer reproduce exactamente los equipos HPE/Aruba u OPNsense.

## Qué se representará en Packet Tracer

Como mínimo:
- Internet/router de operador de forma conceptual;
- firewall/router central equivalente a nivel lógico;
- switch CPD;
- switches PB/P1/P2;
- enlaces trunk;
- VLAN 10,20,30,40,50,60,70,80,90;
- servidores;
- clientes representativos;
- impresoras;
- AP/SSID corporativo y público de forma compatible con las posibilidades de la herramienta.

Objetivo: disponer de una topología fácilmente visualizable y reproducible para memoria/defensa.

## Qué NO se pretende

- reproducir exactamente la GUI o reglas de OPNsense;
- emular HPE Instant On 1960;
- emular AOS-CX como si fuera el mismo sistema;
- repetir P01-P19 si ya están demostradas en el laboratorio principal;
- presentar Packet Tracer como sustituto de las pruebas reales realizadas en VMware.

## GNS3

GNS3 queda en reserva. Solo se utilizará si durante el desarrollo aparece una necesidad experimental que:
1. no pueda resolverse razonablemente en VMware+AOS-CX+OPNsense;
2. aporte una prueba nueva;
3. justifique el tiempo de montaje.

No se reconstruirá todo el laboratorio en GNS3 únicamente para añadir otra herramienta al TFG.

## Justificación

El laboratorio principal ya utiliza software real/virtualizado representativo para switching y firewall. Duplicarlo en otra plataforma aumenta trabajo y riesgo de divergencias sin mejorar necesariamente los resultados. Packet Tracer se utiliza por su valor didáctico y de representación; GNS3 se reserva para una necesidad técnica concreta.
