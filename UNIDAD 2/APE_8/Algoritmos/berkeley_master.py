import socket
import time
from datetime import datetime

ESCLAVOS = [
    ('192.168.56.11', 5002),  # PC2
    ('192.168.56.12', 5002),  # PC3
]
DESFASE_MASTER = 0  # Hora base del coordinador

def formato_hora(ts):
    return datetime.fromtimestamp(ts).strftime('%H:%M:%S.%f')

hora_master = time.time() + DESFASE_MASTER
tiempos = {'MASTER (PC1)': hora_master}
conexiones = {}

print(f"[MAESTRO BERKELEY] Mi hora local: {formato_hora(hora_master)} ({hora_master:.4f})\n")

for ip, port in ESCLAVOS:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((ip, port))
    s.sendall(b"GET_TIME")
    t_esclavo = float(s.recv(1024).decode())
    tiempos[ip] = t_esclavo
    conexiones[ip] = s
    print(f"Hora recibida de {ip}: {formato_hora(t_esclavo)} ({t_esclavo:.4f})")

promedio = sum(tiempos.values()) / len(tiempos)
print(f"\nPromedio calculado: {formato_hora(promedio)} ({promedio:.4f})")
print(f"Ajuste para MASTER (PC1): {promedio - hora_master:+.4f} s")

for ip, s in conexiones.items():
    offset = promedio - tiempos[ip]
    s.sendall(f"{offset}".encode())
    print(f"Enviado ajuste {offset:+.4f} s a {ip}")
    s.close()
