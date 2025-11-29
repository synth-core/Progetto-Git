import math
operazione = input ("Inserire l'operazione che si vuole eseguire(le operazioni sono +, -, *, /, radquad, potenza): ")

if operazione == "+":
    numero1 = float(input ("Scrivi il primo numero: "))
    numero2 = float(input ("Scrivi il secondo numero: "))
    somma = numero1 + numero2
    print(f"{somma}")
    
elif operazione ==  "-":
    numero1 = float(input("Scrivi il primo numero: "))
    numero2 = float(input("Scrivi il secondo numero: "))
    sottrazione = numero1 - numero2
    print(f"{sottrazione}")
    
elif operazione == "*":
    numero1 = float(input("Scrivi il primo numero: "))
    numero2 = float(input("Scrivi il secondo numero: "))
    moltiplicazione = numero1 * numero2
    print(f"{round(moltiplicazione, 2)}")
    
elif operazione == "/":
    numero1 = float(input("Scrivi il primo numero: "))
    numero2 = float(input("Scrivi il secondo numero: "))
    divisione = numero1 / numero2
    print(f"{round(divisione, 2)}")
    
elif operazione == "radquad":
    numero1 = float(input("Scrivi il numero: "))
    radquad = math.sqrt(numero1)
    print(f"{round(radquad, 2)}")
    
elif operazione == "potenza":
    numero1 = float(input("Scrivi il numero: "))
    pot = float(input("Alla potenza di: "))
    potenza = numero1 ** pot
    print(f"{potenza}")
    