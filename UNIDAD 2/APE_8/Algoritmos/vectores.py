import socket
import threading
import json

MI_ID = 0  # 0 = PC1 (Linux), 1 = PC2 (VM1), 2 = PC3 (VM2)
MI_PUERTO = 5004
vector = [0, 0, 0]
lock = threading.Lock()

def escuchar():
    global vector
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(('0.0.0.0', MI_PUERTO))
    print(f"[VECTORES] Nodo {MI_ID} escuchando en UDP {MI_PUERTO}... (Vector inicial={vector})")
    while True:
        data, addr = sock.recvfrom(1024)
        msg = json.loads(data.decode())
        v_rec = msg['vector']
        with lock:
            anterior = vector.copy()
            for i in range(len(vector)):
                vector[i] = max(vector[i], v_rec[i])
            vector[MI_ID] += 1
            print(f"\n[RECIBIDO de {addr[0]}] '{msg['texto']}' | V_recibido={v_rec} | Mi V: {anterior} -> Nuevo V={vector}")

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
        vector[MI_ID] += 1
        paquete = json.dumps({'vector': vector, 'texto': texto})
        sock_envio.sendto(paquete.encode(), (destino, MI_PUERTO))
        print(f"[ENVIADO a {destino}] '{texto}' | Nuevo V={vector}")
