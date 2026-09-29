# Plantilla de implementación de reglas por interfaz

Usar esta ficha cada vez que se configure una VLAN. No marcar una regla como validada hasta ejecutar una prueba real.

## Ficha
**Interfaz/VLAN:**  
**Red:**  
**Gateway OPNsense:**  
**Cliente de prueba:**  
**Puerto access del switch:**  
**Estado DHCP:** estático / Kea / no aplica

### Reglas
| Orden | Acción | IPv4/IPv6 | Protocolo | Origen | Puerto origen | Destino | Puerto destino | Descripción | Estado |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Pass/Block | IPv4 | | | any | | | | Pendiente |
| 2 | Pass/Block | IPv4 | | | any | | | | Pendiente |
| 3 | Pass/Block | IPv4 | | | any | | | | Pendiente |

### Pruebas
| Prueba | Resultado esperado | Resultado real | Evidencia |
|---|---|---|---|
| IP/gateway correctos | | | |
| DNS permitido/bloqueado | | | |
| SMB permitido/bloqueado | | | |
| Impresión permitida/bloqueada | | | |
| Acceso a GESTION | | | |
| Acceso a otra VLAN de usuarios | | | |
| Internet | | | |
| Log de OPNsense | | | |

### Cierre
- [ ] Reglas ordenadas de más específicas a más generales.
- [ ] No existe un allow-any previo que invalide los bloqueos.
- [ ] Se han probado permisos.
- [ ] Se han probado denegaciones.
- [ ] Se han retirado reglas temporales.
- [ ] Evidencias guardadas.
- [ ] Pruebas P01-P19 actualizadas.
