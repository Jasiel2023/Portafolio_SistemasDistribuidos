# APE 3 - Aplicacion distribuida con microservicios

Proyecto con frontend React/Vite, un API Gateway y cinco microservicios Spring
Boot. La aplicacion presenta una guia interactiva y expone los servicios a
traves del gateway.

## Ejecucion recomendada con Docker

Requisitos: Docker Desktop con Docker Compose.

```bash
cd sistemas-distribuidos-practica
docker compose up --build
```

Abre `http://localhost:5173`. El gateway queda disponible en
`http://localhost:3000`. Para detener todos los servicios usa `Ctrl+C` y, si
es necesario, `docker compose down`.

## Ejecucion manual

Requiere Java 17, Maven y Node.js LTS. Desde `sistemas-distribuidos-practica`:

```bash
mvn -f backend/gateway/pom.xml package
for servicio in 1 2 3 4 5; do
  mvn -f backend/microservicios/microservicio-$servicio/pom.xml package
done
npm --prefix frontend install
npm --prefix frontend run dev
```

En terminales separadas inicia los JAR generados y el gateway. El README de
`sistemas-distribuidos-practica` contiene la lista completa de rutas y detalles.

## Evidencia

La evidencia se encuentra en `APE3_Grupo5.pdf`.
