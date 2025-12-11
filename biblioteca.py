import random 
import time 
from datetime import datetime

repetir = "S"
while repetir == "S":
    print("Sistema iniciando...") 
    time.sleep(2)
    sorteio = int(input("Quantos numeros foram vendidos?:"))
    numero1 = random.randint(1,sorteio) 
    agora = datetime.now()

    print("Primeiro numero gerado:", numero1)
    print("Horario:", agora) 
    repetir = (input("Voce deseja continuar S/N: "))