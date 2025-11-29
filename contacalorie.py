i = 1
somma = 0
numero_pasti = int(input("Quanti pasti hai mangiato oggi?: "))
while i <= numero_pasti:
     calorie = int(input("Quante calorie aveva il pasto?: "))
     somma = calorie + calorie
     i = i + 1

if somma > 2000:
    print("Attenzione, hai superato il limite!")
elif somma == 2000:
    print("Attenzione, sei al limite.")
else:
    print("Bravo, sei nei limiti!")