# APE 5 - Telemetria IoT con MQTT y RabbitMQ

La practica simula sensores de una flota de vehiculos. MQTT recibe los datos,
un puente los reenvia a RabbitMQ y el suscriptor los almacena o muestra como
alertas.

## Requisitos

- Docker Desktop con Docker Compose.
- Python 3.10 o superior.
- Dependencias Python: `paho-mqtt` y `pika`.

## Ejecucion

Desde `trabajo`, instala las dependencias y levanta los brokers:

```bash
cd trabajo
python3 -m pip install paho-mqtt pika
docker compose up -d
```

En tres terminales separadas, desde `trabajo`, ejecuta:

```bash
python3 suscriptor.py
python3 mqtt_rabbitmq_bridge.py
python3 sensor_simulador.py
```

El simulador publica datos para tres vehiculos. El suscriptor registra la
telemetria en `telemetria.db`; la consola de RabbitMQ esta disponible en
`http://localhost:15672` con usuario y clave `guest`.

Para detener el escenario:

```bash
docker compose down
```

## Evidencia

La evidencia se encuentra en `APE5_Grupo5.pdf`.
