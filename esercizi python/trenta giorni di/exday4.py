while True:
    operazione = input("Che operazione vuoi svolgere? (+ - * /): ")

if operazione == '+':
    num1 = int(input("Inserire il primo numero: "))
    num2 = int(input("Inserire il secondo numero: "))
    somma = num1 + num2
    print(f"La somma tra {num1} e {num2} è: {somma}")

elif operazione == '-':
    num1 = int(input("Inserire il primo numero: "))
    num2 = int(input("Inserire il secondo numero: "))
    differenza = num1 - num2
    print(f"La differenza tra {num1} e {num2} è: {differenza}")

elif operazione == '*':
    num1 = int(input("Inserire il primo numero: "))
    num2 = int(input("Inserire il secondo numero: "))
    moltiplicazione = num1 * num2
    print(f"La moltiplicazione tra {num1} e {num2} è: {moltiplicazione}")

elif operazione == '/':
    num1 = int(input("Inserire il primo numero: "))
    num2 = int(input("Inserire il secondo numero: "))
    
    if num2 == 0:
        print("Errore: non puoi dividere per zero!")
    else:
        divisione = num1 / num2
        print(f"La divisione tra {num1} e {num2} è: {divisione}")

else:
    print("ERRORE")