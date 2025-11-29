#GUESS THE NUMBER!!!!
import time
import random

print("--- Hello dear user and welcome to: **GUESS THE NUMBER** where you have to guess the number.\n")
time.sleep(3)

print("There are 3 different modes, each with differents difficulties!\n")
time.sleep(3)
    
print("Here's what you should know about the modes:\n -Easy mode: You choose the range that the mystery number is in (x, y)...\n -Mid mode: You can choose the end range of the number (?, y)...\n -Hard Mode: you don't know anything (?, ?)\n")
time.sleep(3)

decision = int(input("please select the mode:\n press '0' for Easy mode\n press '1' for Mid mode\n press '2' for Hard mode.\n"))

if decision == 0:
    print("You choose the **EASY MODE**")
    time.sleep(2)
    start = int(input("Choose the start number (x): "))
    end = int(input("Choose the number where it should end the range (y): "))
    user_number = int(input("Enter your first try: "))
    random_num = random.randint(start, end)
    while user_number != random_num:
        print("You Failed...")
        user_number = int(input("Please, retry:"))