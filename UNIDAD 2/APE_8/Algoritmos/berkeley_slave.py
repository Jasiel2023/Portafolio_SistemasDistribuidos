import socket
import time
from datetime import datetime

HOST = '0.0.0.0'
PORT = 5002
DESFASE = 300  # En PC2 pon 300 (+5 min). En PC3 pon -300 (-5 min).

def formato_hora(ts):
    return datetime.fromtimestamp(ts).strftime('%H:%M:%S.%f')

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen()
    print(f"[ESCLAVO BERKELEY] Esperando al maestro en puerto {PORT}...")
    conn, addr = s.accept()
    with conn:
        req = conn.recv(1024).decode()
        if req == "GET_TIME":
            hora_local = time.time() + DESFASE
            print(f"\nSolicitud recibida de {addr[0]}")
            print(f"Mi hora local enviada: {formato_hora(hora_local)} ({hora_local:.4f})")
            conn.sendall(f"{hora_local}".encode())

            offset = float(conn.recv(1024).decode())
            hora_ajustada = hora_local + offset
            print(f"Ajuste recibido (offset): {offset:+.4f} segundos")
            print(f"Nueva hora sincronizada:  {formato_hora(hora_ajustada)} ({hora_ajustada:.4f})")
