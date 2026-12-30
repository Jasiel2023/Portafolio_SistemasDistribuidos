# APE 10 - Algoritmo de elección Bully

## Descripción

Implementación académica del algoritmo Bully en Java para simular la
elección de un coordinador en un sistema distribuido ante la falla
del proceso que posee el identificador más alto.

## Requisitos

- JDK 17 o superior.
- Terminal o consola.
- Git, para descargar el repositorio.

No se requiere Docker, Maven, bases de datos ni bibliotecas externas.

## Estructura

- `Practica_Bully/Main.java`: escenario básico con cinco procesos.
- `Practica_Bully/Proceso.java`: representación de los procesos, estados y mensajes.
- `Practica_Bully/Bully.java`: lógica de elección del coordinador.
- `Practica_Bully/PruebasBully.java`: pruebas con 5, 10, 15 y 20 procesos.
- `Practica_Bully/salidas/pruebas_bully.txt`: resultados experimentales.

## Descargar el repositorio

```bash
git clone https://github.com/Sebaslsst/Sistemas_Distribuidos_Portafolio.git
cd Sistemas_Distribuidos_Portafolio/APE_10
```

## Compilar

Verificar la instalación de Java:

```bash
java -version
javac -version
```

Compilar las clases:

```bash
mkdir -p build
javac -d build Practica_Bully/*.java
```

## Ejecutar el escenario básico

```bash
java -cp build Main
```

El escenario inicializa cinco procesos, establece P5 como coordinador,
simula su falla y permite que P2 inicie la elección.

El resultado esperado es que P4 sea elegido como nuevo coordinador.

## Ejecutar las pruebas experimentales

```bash
java -cp build PruebasBully
```

Para guardar una nueva ejecución:

```bash
mkdir -p resultados
java -cp build PruebasBully | tee resultados/pruebas_bully.txt
```

## Resultados esperados

| Procesos | Coordinador inicial | Nuevo coordinador |
|----------|---------------------|-------------------|
| 5 | P5 | P4 |
| 9 | P9 | P8 |
| 17 | P17 | P16 |

Cada escenario verifica que el nuevo coordinador corresponda al
proceso activo de mayor identificador.

## Funcionamiento

1. Se inicializan los procesos como activos.
2. El proceso de mayor identificador actúa como coordinador.
3. Se simula la falla del coordinador.
4. P2 detecta la falla mediante un mensaje PING.
5. Se intercambian mensajes ELECTION y OK.
6. El proceso activo de mayor identificador emite COORDINATOR.
7. Se registra la cantidad de mensajes y el tiempo de convergencia.

## Alcance

Los procesos y los mensajes se simulan mediante objetos Java dentro
de una misma JVM. Los tiempos de convergencia representan el tiempo
de ejecución de esta simulación, no latencias de una red física.

## Autor

Leonardo Sebastian Sánchez Torres  
Carrera de Computación  
Universidad Nacional de Loja
