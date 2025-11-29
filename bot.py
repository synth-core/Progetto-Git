print("         BENVENUTO ALLA CALCOLATRICE!         ")
i = 1
i2 = 1
somma = 0
sottrazione = 0
moltiplicazione = 1
divisione = 1
while i != 0:
    operazione = input("Che operazione vuoi eseguire?, le operazioni sono somma, sottrazione, moltiplicazione e potenza:  ")
    if operazione.strip().lower() == "somma":
        numero = int(input("Quanti numeri vuoi inserire?: "))
        while i2 <= numero:
            num = int(input("Inserire il numero: "))
            somma = somma + num
            i2+=1
    print(somma)
    esci = int(input("Premi 0 per uscire o 1 per continuare: "))
    if esci == 0:
        break
    else:
        i2 = 1
        operazione = input("Che operazione vuoi eseguire?, le operazioni sono somma, sottrazione, moltiplicazione e potenza:  ")
    if operazione.strip().lower() == "sottrazione":
        numero = int(input("Quanti numeri vuoi inserire?: "))
        while i2 <= numero:
            num = int(input("Inserire il numero: "))
            sottrazione = num - sottrazione
            i2+=1
    print(sottrazione)
    esci = int(input("Premi 0 per uscire o 1 per continuare: "))
    if esci == 0:
        break