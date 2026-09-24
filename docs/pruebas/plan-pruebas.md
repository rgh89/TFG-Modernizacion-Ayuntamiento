# Plan de pruebas

Las pruebas se definen antes de su ejecución para comparar de forma objetiva el comportamiento esperado con el observado.

| ID | Objetivo | Resultado esperado |
|---|---|---|
| P01 | Comunicación entre clientes de una misma VLAN y mismo switch | Permitida |
| P02 | Comunicación de una misma VLAN a través de switches diferentes | Permitida |
| P03 | Verificar transporte de VLAN a través de trunk 802.1Q | Correcto |
| P04 | Comunicación entre VLAN sin autorización | Bloqueada |
| P05 | Usuario corporativo hacia recurso autorizado | Permitida |
| P06 | Usuario corporativo hacia recurso restringido | Bloqueada |
| P07 | Cliente autorizado hacia servicio de servidor | Permitida |
| P08 | Cliente no autorizado hacia servicio restringido de servidor | Bloqueada |
| P09 | PC de Informática autorizado hacia VLAN GESTION | Permitida |
| P10 | Usuario no privilegiado hacia VLAN GESTION | Bloqueada |
| P11 | WIFI_CORP hacia recursos internos autorizados | Permitida |
| P12 | WIFI_CORP hacia Internet | Permitida |
| P13 | WIFI_INVITADOS hacia Internet | Permitida |
| P14 | WIFI_INVITADOS hacia redes internas | Bloqueada |
| P15 | WIFI_INVITADOS hacia VLAN GESTION | Bloqueada |
| P16 | Usuario corporativo hacia servicio de impresión | Permitida |
| P17 | Usuario normal hacia administración HTTP/HTTPS de impresora | Bloqueada |
| P18 | PC de Informática hacia administración de impresora | Permitida |
| P19 | Equipo de Urbanismo en VLAN30 hacia VLAN GESTION | Bloqueada |

## Registro de cada prueba

Para cada ejecución se documentará:
- condiciones iniciales;
- origen y destino;
- acción realizada;
- resultado esperado;
- resultado observado;
- cumplimiento;
- evidencia asociada (EV-XX).

Las pruebas podrán ajustarse antes de su ejecución si la implementación final requiere cambios, dejando constancia de ellos.
