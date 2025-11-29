name = input("Type your name: ")

while name == "":
    print("You didn't enter anything!")
    name = input("Enter your name: ")

print(f"Hello {name}")
