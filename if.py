age = int(input("Enter your age to enter the party: "))

if age >=100:
    print("You're too old to sign up")
elif age >= 18:
    print("Welcome to the party")
elif age < 0:
    print("You haven't been born yet")
else: 
    print("You're not allowed to the party")
