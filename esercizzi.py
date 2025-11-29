#Chiedi un numero N e calcola la somma da 1 a N.
N = int(input("Scrivere un numero e farò la somma da 1 fino a quel numero: "))
i = 1
somma = 1
while somma != N:
    somma = somma + somma
    print(somma)
    i = i + i