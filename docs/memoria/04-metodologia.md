# 4. Metodología

> Borrador de trabajo adaptado a **TFG Tipo B — Investigación aplicada**.

## 4.1 Enfoque de investigación

Se adopta una metodología aplicada y experimental. El objeto de estudio es una arquitectura de red diseñada para un entorno municipal ficticio y reproducida mediante un laboratorio virtual. La investigación no pretende limitarse a describir una propuesta técnica, sino comprobar mediante pruebas repetibles si la solución satisface las condiciones definidas de segmentación, conectividad y control de comunicaciones.

El proceso se organiza en cinco fases: definición del escenario y requisitos, diseño de la solución, implementación incremental, ejecución de experimentos y análisis de resultados.

## 4.2 Escenario experimental

El laboratorio representa una sede municipal con diferentes perfiles funcionales, servicios corporativos, puestos de trabajo, impresoras, infraestructura de gestión y acceso inalámbrico corporativo y público.

La arquitectura experimental utiliza VMware Workstation como plataforma de virtualización, OPNsense para encaminamiento y filtrado inter-VLAN, AOS-CX virtual para representar la conmutación gestionada y máquinas virtuales Windows y Debian para reproducir servicios y clientes representativos.

Las decisiones de implementación, direccionamiento, VLAN, trunks y servicios se documentan separadamente para permitir reconstruir el escenario.

## 4.3 Variables y criterios de observación

La variable independiente principal es la aplicación de la arquitectura segmentada y de su política de comunicaciones.

Como resultados observables se registrarán, según la prueba:

- existencia o ausencia de conectividad entre origen y destino;
- acceso correcto o denegado al servicio previsto;
- pertenencia del tráfico al segmento correspondiente;
- transporte de las VLAN previstas por los enlaces troncales;
- asignación de direccionamiento cuando proceda;
- registro del tráfico permitido o bloqueado cuando exista evidencia en firewall;
- persistencia de la configuración necesaria para repetir la prueba;
- mantenimiento de conectividad exterior y retorno al enlace prioritario en la prueba de failover/failback asociada a RQ4/H4.

Los resultados se expresarán principalmente como **cumple / no cumple**, acompañados del dato técnico observado y de su evidencia. No se introducirán métricas que no hayan sido realmente medidas.

## 4.4 Procedimiento experimental

La construcción del laboratorio se realiza de forma incremental para aislar fallos y conservar trazabilidad. Antes de evaluar la política final se comprueba por separado la conectividad de capa 2, los trunks 802.1Q, las puertas de enlace, el encaminamiento y los servicios necesarios.

La batería definitiva P01-P19 constituye el instrumento de validación. Para cada prueba se registraron:

1. objetivo y RQ/H relacionada;
2. condiciones iniciales;
3. origen y destino;
4. procedimiento;
5. resultado esperado;
6. resultado observado;
7. evidencia asociada;
8. cumplimiento e interpretación.

Las reglas temporales empleadas exclusivamente para diagnóstico no formarán parte de la evaluación final y deberán retirarse o quedar claramente identificadas antes de ejecutar la batería definitiva.

## 4.5 Recogida de datos y evidencias

Los resultados de P01-P19 forman el conjunto de datos experimental del TFG. Se conservarán en formato estructurado y trazable, enlazando cada registro con las evidencias disponibles: capturas, salidas de comandos, configuraciones, registros del firewall o comprobaciones de servicios.

Cada evidencia deberá demostrar una afirmación concreta. Las capturas meramente decorativas no se considerarán resultado experimental.

## 4.6 Análisis

El análisis se realizará en dos niveles:

- **por prueba**, comparando resultado esperado y observado;
- **por RQ/H**, agregando las pruebas relacionadas y determinando si la evidencia disponible apoya o no la hipótesis correspondiente. P18 se utiliza específicamente para contrastar RQ4/H4 sobre disponibilidad de la conectividad exterior; P19 se mantiene como prueba metodológica de persistencia y reproducibilidad.

Podrá calcularse el porcentaje de pruebas satisfactorias global y por bloque, pero este valor se obtendrá únicamente después de ejecutar el conjunto definitivo. Las incidencias encontradas durante la construcción del laboratorio se analizarán separadamente cuando aporten información sobre la reproducibilidad o las limitaciones del entorno.

## 4.7 Reproducibilidad

La reproducibilidad se apoya en la documentación de la topología, direccionamiento, VLAN, interfaces, configuraciones relevantes, versiones de software, matriz de comunicaciones, procedimiento P01-P19 y evidencias.

El repositorio GitHub mantiene la evolución progresiva del trabajo. No se incorporarán como resultados finales pruebas no ejecutadas ni datos generados para completar artificialmente el análisis.

## 4.8 Limitaciones metodológicas

El entorno es una representación virtual y controlada de una infraestructura municipal, por lo que los resultados permiten evaluar el comportamiento funcional de la arquitectura propuesta, pero no equivalen a una medición de rendimiento de hardware físico ni a una auditoría de seguridad completa. Estas cuestiones deberán distinguirse expresamente al interpretar los resultados.
