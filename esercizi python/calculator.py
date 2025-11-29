num1 = float(input("Enter the first number: "))
operator = input("Enter an operator (+ - * /): ")
num2 = float(input("Enter the second number: "))

if operator == '+':
    sum = num1 + num2
    print(sum)
elif operator == '-':
    subtraction = num1 - num2
    print(subtraction)
elif operator == '*':
    moltiplication = num1 * num2
    print(moltiplication)
elif operator == '/':
    if num2 != 0:
        division = num1 / num2
        print(division)
    else:
        print("Syntax Error")
else:
    print("Syntax Error")