# APE 8 - Sincronizacion de relojes distribuidos

La carpeta `Algoritmos` contiene implementaciones de Cristian, Berkeley,
Lamport y relojes vectoriales usando sockets TCP y UDP.

## Cristian

Requiere Python 3.10 o superior y dos terminales. En el servidor:

```bash
cd Algoritmos
python3 cristian_server.py
```

En el cliente, cambia `SERVER_IP` en `cristian_client.py` por la IP del
servidor si no se ejecuta en el mismo equipo y ejecuta:

```bash
python3 cristian_client.py
```

## Berkeley

Ejecuta `berkeley_slave.py` en cada equipo esclavo y configura su valor
`DESFASE`. Luego actualiza la lista `ESCLAVOS` de `berkeley_master.py` con las
IPs de los esclavos y ejecuta el maestro:

```bash
python3 berkeley_slave.py
python3 berkeley_master.py
```

El esclavo escucha TCP en el puerto 5002 y el maestro calcula y envia el
ajuste de hora.

## Lamport y relojes vectoriales

Ejecuta el programa correspondiente en cada nodo, ajustando `MI_ID` en
`vectores.py` para que sea diferente en cada equipo:

```bash
python3 lamport.py
python3 vectores.py
```

Ambos programas solicitan la IP destino. Lamport usa UDP en el puerto 5003 y
vectores usa UDP en el puerto 5004. Las IPs y puertos deben ser accesibles en
el firewall de cada equipo.

## Evidencia

La evidencia se encuentra en `APE_ 8_QuezadaJasiel.pdf`.
