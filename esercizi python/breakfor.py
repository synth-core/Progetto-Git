for i in range(10):
    if i==5:
        break #il ciclo si ferma qui
    print(i) #stampa 0, 1, 2, 3, 4
    
for i in range(10):
    if i%2 == 0:
        continue #salta i numeri pari
    print(i) #stampa 1, 3, 5, 7, 9