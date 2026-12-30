# APE 2 - Cliente-servidor con archivos compartidos

La practica simula una comunicacion distribuida usando dos procesos Python y
una carpeta compartida. El cliente escribe un mensaje, el servidor lo lee,
convierte a mayusculas y lo invierte, y finalmente el cliente lee la respuesta.

## Requisitos

- Python 3.10 o superior.
- Dos terminales.

## Ejecucion

Los scripts usan rutas relativas. Ejecuta cada comando desde la carpeta del
script correspondiente.

En la primera terminal, inicia el servidor:

```bash
cd trabajo/Servidor
python3 servidor.py
```

En la segunda terminal, inicia el cliente:

```bash
cd trabajo/Cliente
python3 cliente.py
```

Escribe un mensaje cuando el cliente lo solicite. Por ejemplo, `hola` produce
`ALOH`. Los archivos `entrada_servidor.txt` y `salida_servidor.txt` funcionan
como medio de intercambio.

## Evidencia

La evidencia de la actividad se encuentra en `APE_2_Quezada_Jasiel.pdf`.
