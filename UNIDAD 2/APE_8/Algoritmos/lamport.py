import socket
import threading
import json

MI_IP = '0.0.0.0'
MI_PUERTO = 5003
reloj_lamport = 0
lock = threading.Lock()

def escuchar():
    global reloj_lamport
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((MI_IP, MI_PUERTO))
    print(f"[LAMPORT] Escuchando en UDP {MI_PUERTO}... (Reloj inicial L={reloj_lamport})")
    while True:
        data, addr = sock.recvfrom(1024)
        msg = json.loads(data.decode())
        with lock:
            anterior = reloj_lamport
            reloj_lamport = max(reloj_lamport, msg['reloj']) + 1
            print(f"\n[RECIBIDO de {addr[0]}] '{msg['texto']}' | L_recibido={msg['reloj']} | Mi L: {anterior} -> Nuevo L={reloj_lamport}")

threading.Thread(target=escuchar, daemon=True).start()
sock_envio = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("Escribe la IP destino:")
print("  PC1 (Linux): 192.168.56.1")
print("  PC2 (VM1):   192.168.56.11")
print("  PC3 (VM2):   192.168.56.12\n")

while True:
    destino = input("IP destino: ").strip()
    if not destino:
        continue
    texto = input("Mensaje: ")
    with lock:
        reloj_lamport += 1
        paquete = json.dumps({'reloj': reloj_lamport, 'texto': texto})
        sock_envio.sendto(paquete.encode(), (destino, MI_PUERTO))
        print(f"[ENVIADO a {destino}] '{texto}' | Nuevo L={reloj_lamport}")
