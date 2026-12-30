import socket
import time

SERVER_IP = '192.168.56.1'
PORT = 5001

t1 = time.time()
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((SERVER_IP, PORT))
    s.sendall(b"TIME_REQUEST")
    data = s.recv(1024)
    t3 = time.time()

t2 = float(data.decode())
rtt = t3 - t1
delay = rtt / 2
nuevo_tiempo = t2 + delay

print(f"t1 (antes de enviar): {t1:.6f}")
print(f"t2 (hora servidor):   {t2:.6f}")
print(f"t3 (al recibir):      {t3:.6f}")
print(f"RTT (t3 - t1):        {rtt:.6f} s")
print(f"Delay (RTT / 2):      {delay:.6f} s")
print(f"Nuevo tiempo ajustado:{time.ctime(nuevo_tiempo)} ({nuevo_tiempo:.6f})")
