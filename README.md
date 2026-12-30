# Portafolio de Sistemas Distribuidos

Portafolio academico de las actividades practicas experimentales (APE) de la
asignatura **Sistemas Distribuidos**. El repositorio esta organizado por
unidades y cada actividad incluye su evidencia en PDF y, cuando corresponde,
el codigo fuente ejecutable.

## Contenido

### Unidad 1

| APE | Tema o contenido | Documentacion |
|---|---|---|
| APE 1 | Evidencia de la actividad | [README](UNIDAD_1/README.md) |
| APE 2 | Comunicacion cliente-servidor mediante archivos compartidos | [README](UNIDAD_1/APE_2/README.md) |
| APE 3 | Arquitectura de microservicios con frontend, gateway y Spring Boot | [README](UNIDAD_1/APE_3/README.md) |
| APE 5 | Telemetria IoT con MQTT y RabbitMQ | [README](UNIDAD_1/APE_5/README.md) |
| APE 6 | Integracion MQTT, RabbitMQ, SQLite y monitor de flota | [README](UNIDAD_1/APE_6/README.md) |

### Unidad 2

| APE | Tema o contenido | Documentacion |
|---|---|---|
| APE 7 | Evidencia de la actividad | [README](<UNIDAD 2/APE_7/README.md>) |
| APE 8 | Sincronizacion y ordenamiento de relojes distribuidos | [README](<UNIDAD 2/APE_8/README.md>) |
| APE 9 | Algoritmos de exclusion mutua distribuida | [README](<UNIDAD 2/APE9/README.md>) |
| APE 10 | Algoritmo de eleccion Bully | [README](<UNIDAD 2/APE_10/README.md>) |
| APE 11 | Evidencia de la actividad | [README](<UNIDAD 2/APE11/README.md>) |

## Requisitos generales

- Python 3.10 o superior para los APEs basados en Python.
- JDK 17 o superior y Maven para los proyectos Java.
- Node.js LTS para el frontend del APE 3.
- Docker Desktop y Docker Compose para los escenarios con brokers o servicios.

Cada README de actividad contiene los requisitos especificos y los comandos de
ejecucion. Los comandos deben ejecutarse desde la carpeta indicada en cada
guia, no necesariamente desde la raiz del repositorio.

## Consideraciones

- Los archivos PDF son las evidencias entregadas de cada actividad.
- No se deben subir `node_modules`, `target`, `dist`, bases de datos generadas
  ni archivos con credenciales.
- Los programas que permanecen escuchando deben detenerse con `Ctrl+C`.
