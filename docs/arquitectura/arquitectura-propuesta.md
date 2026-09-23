# Arquitectura propuesta

## 1. Objetivo

La arquitectura propuesta tiene como objetivo modernizar la infraestructura
tecnológica del escenario municipal mediante la segmentación de la red,
la centralización de usuarios y equipos y la incorporación de servicios
centralizados.

La solución se diseña teniendo en cuenta tanto una posible implantación real
como su reproducción parcial en un entorno de laboratorio virtualizado.

## 2. Sedes

La infraestructura estará formada por dos ubicaciones principales:

### Sede 1 - Casa Consistorial

Concentrará los principales servicios administrativos y tecnológicos del
Ayuntamiento.

Entre los servicios y departamentos representados se encontrarán:

- Secretaría.
- Registro.
- Intervención.
- Otros servicios administrativos.
- Infraestructura de servidores.

### Sede 2 - Servicios de emergencia

Representará una ubicación independiente destinada a servicios municipales
como Policía Local.

Esta sede deberá disponer de conectividad con los recursos corporativos
autorizados de la sede principal.

## 3. Componentes principales

La arquitectura propuesta estará formada por:

- Firewall perimetral.
- Redes segmentadas mediante VLAN.
- Servidor de Active Directory.
- Servicio DNS.
- Servicio DHCP.
- Almacenamiento compartido.
- Sistema de copias de seguridad.
- Equipos cliente integrados en el dominio.
- Acceso remoto mediante VPN.

## 4. Segmentación de red

La infraestructura se dividirá en diferentes redes lógicas mediante VLAN.

La segmentación permitirá separar los principales grupos de usuarios,
servidores y servicios y establecer políticas de comunicación específicas
entre ellos mediante el firewall.

La definición definitiva de las VLAN y del direccionamiento IP se documentará
en un documento específico.

## 5. Gestión centralizada

Active Directory se utilizará para centralizar la administración de usuarios
y equipos.

Se definirán unidades organizativas, usuarios, grupos y políticas de grupo
representativas de la estructura municipal.

Los servicios DNS y DHCP se integrarán en la infraestructura para proporcionar
resolución de nombres y configuración automática de red.

## 6. Comunicaciones y acceso remoto

El firewall será el elemento encargado de controlar las comunicaciones entre
los diferentes segmentos de red.

Las políticas se definirán siguiendo el principio de permitir únicamente las
comunicaciones necesarias entre los distintos segmentos.

También se configurará un mecanismo de acceso remoto mediante VPN para permitir
que usuarios autorizados puedan acceder a determinados recursos internos.

## 7. Almacenamiento y copias de seguridad

Se dispondrá de almacenamiento compartido para centralizar determinados
documentos y recursos.

Los permisos de acceso se asignarán en función de los usuarios o grupos
definidos en Active Directory.

También se implementará un mecanismo básico de copia de seguridad y se
realizará al menos una prueba de recuperación de información.

## 8. Entorno de laboratorio

La arquitectura será reproducida parcialmente mediante virtualización.

El laboratorio incluirá únicamente los componentes necesarios para validar
las preguntas de investigación y las hipótesis definidas en el TFG, sin
pretender reproducir a escala completa la infraestructura de un ayuntamiento.
