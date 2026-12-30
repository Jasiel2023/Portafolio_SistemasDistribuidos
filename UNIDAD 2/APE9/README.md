# APE 9 - Exclusion mutua distribuida

`algoritmos_exclusion.py` simula tres estrategias con tres nodos y dos
entradas por nodo a la seccion critica: servidor centralizado, Ricart y
Agrawala, y anillo de token.

## Requisitos

- Python 3.10 o superior.
- No requiere bibliotecas externas.

## Ejecucion

```bash
python3 algoritmos_exclusion.py
```

Selecciona una opcion del menu:

1. Servidor centralizado.
2. Ricart y Agrawala.
3. Anillo de token.

La salida de la terminal muestra cuando cada nodo entra y sale de la seccion
critica. El programa usa `multiprocessing`, por lo que debe ejecutarse como un
script y no pegarse directamente en un interprete interactivo.

## Evidencia

La evidencia se encuentra en `APE_9_QuezadaJasiel.pdf`.
