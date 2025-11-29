somma = 0
while somma < 100:
 numero= int(input("Inserire un numero: "))
 if numero > 100:
     print("Attenzione, hai scritto un valore più grande di 100!")
 elif numero == 100:
    print("Attenzione, hai scritto il numero 100")
 somma = somma + numero
 
print(f"Hai superato 100! La somma è {somma}")