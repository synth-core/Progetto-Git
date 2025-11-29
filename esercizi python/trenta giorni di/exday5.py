# parte 1 della traccia
lista = (1, 2, 3)
evil_Lista = lista
print(id(lista))
print(id(evil_Lista))
print(bool(lista == evil_Lista))

# parte 2 della traccia
numbers = [1, 2, 3, 4]
new_numbers = numbers + [5]

print(id(numbers))
print(id(new_numbers)) 
# differents ids
numbers = [1, 2, 3, 4]
numbers.append(5)
print(id(numbers))
# are new_numbers and numbers the same thing? no.
# What about numbers before and after we append 5? it changed id.


number = int(input("Enter a number: "))

if number > 0:
    print(f"The number {number} is positive")
elif number == 0:
    print(f"The number {number} is 0")
else:
    print(f"The number {number} is negative")
    
    
hours_worked = int(input("How many hours did you worked?: "))
hourly_wage = int(input("How much is your hourly wage?: "))

if hours_worked > 40:
    