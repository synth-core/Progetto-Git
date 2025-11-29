import random
i = 1
numero_random = random.randint(1, 10)
numero_guest = int(input("Inserire un numero da 1 a 10: "))
while numero_guest != numero_random:
    print("Non hai indovinato")
    numero_guest = int(input("Inserire nuovamente un numero da 1 a 10: "))
    i = i + 1
   
if i>1: 
    print(f"Hai indovinato il numero in {i} tentativi!!")

else:
    print("Hai indovinato il numero in un tentativo, complimenti!!")