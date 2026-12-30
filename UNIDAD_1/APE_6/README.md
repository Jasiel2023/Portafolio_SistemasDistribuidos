# APE 6 - Monitor de flota distribuido

Esta actividad amplia la telemetria IoT con MQTT, un puente hacia RabbitMQ,
consumidores de colas, persistencia SQLite y una aplicacion Spring Boot.

## Python: MQTT y RabbitMQ

Requiere Docker y Python 3.10 o superior. Desde `practica_mqtt`:

```bash
python3 -m pip install paho-mqtt pika
docker compose up -d
```

En terminales separadas, ejecuta en este orden:

```bash
python3 mqtt_rabbitmq_bridge.py
python3 consumidor_rabbitmq.py
python3 suscriptor_sqlite.py
python3 sensor_simulador.py
```

La base `telemetria.db` se crea automaticamente. RabbitMQ esta disponible en
`http://localhost:15672`; el usuario configurado por defecto en el bridge es
`admin` y la clave `admin123`.

## Aplicacion Spring Boot

Requiere Java 17 y Maven. Desde `practica_mqtt/fleet-monitor`:

```bash
./mvnw spring-boot:run
```

En Windows puede usarse `mvnw.cmd spring-boot:run`. La aplicacion usa RabbitMQ
para consumir la telemetria y H2 como base de datos local.

Para detener los brokers:

```bash
docker compose down
```

## Evidencia

La evidencia se encuentra en `APE6_Grupo5.pdf`.
