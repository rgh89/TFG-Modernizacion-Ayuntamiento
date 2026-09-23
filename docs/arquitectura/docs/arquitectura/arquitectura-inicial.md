# Arquitectura inicial

## 1. Descripción del escenario

El proyecto parte de un escenario representativo de una administración
municipal que dispone de diferentes departamentos y servicios que necesitan
acceder a recursos tecnológicos comunes.

La infraestructura se distribuye principalmente entre una sede central,
correspondiente a la Casa Consistorial, y una segunda ubicación destinada a
servicios de emergencias, como Policía Local.

## 2. Situación inicial

La infraestructura de partida presenta una serie de limitaciones que dificultan
su administración y crecimiento:

- Ausencia de una segmentación lógica adecuada de la red.
- Gestión independiente de usuarios y equipos.
- Ausencia de un dominio corporativo basado en Active Directory.
- Recursos de almacenamiento distribuidos entre los diferentes departamentos.
- Ausencia de un mecanismo común de acceso remoto a los recursos corporativos.
- Dificultad para aplicar políticas de administración de forma centralizada.

## 3. Necesidades identificadas

A partir del análisis de la situación inicial se identifican las siguientes
necesidades:

- Segmentar la infraestructura de red.
- Centralizar la administración de usuarios y equipos.
- Implantar servicios centralizados de DNS y DHCP.
- Establecer mecanismos de control de las comunicaciones entre redes.
- Centralizar determinados recursos compartidos.
- Disponer de un sistema de copias de seguridad y recuperación.
- Proporcionar acceso remoto controlado mediante VPN.

## 4. Propuesta general

La solución propuesta se basará en una arquitectura segmentada mediante VLAN,
utilizando un firewall como elemento de control de las comunicaciones.

La infraestructura incorporará servicios de Active Directory, DNS y DHCP para
centralizar la administración de usuarios y equipos. También se dispondrá de
almacenamiento compartido, mecanismos de copia de seguridad y acceso remoto
mediante VPN.

La arquitectura será reproducida parcialmente en un laboratorio virtualizado
para comprobar el funcionamiento conjunto de sus principales componentes.
