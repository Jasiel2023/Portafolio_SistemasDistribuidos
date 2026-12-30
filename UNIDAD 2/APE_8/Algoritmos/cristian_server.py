import socket
import time

HOST = '0.0.0.0'
PORT = 5001

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen()
    print(f"[SERVIDOR CRISTIAN] Escuchando en puerto {PORT}...")
    while True:
        conn, addr = s.accept()
        with conn:
            data = conn.recv(1024)
            if data:
                t2 = time.time()
                conn.sendall(f"{t2}".encode())
                print(f"Solicitud de {addr[0]} -> Enviado t2={t2:.6f} ({time.ctime(t2)})")
