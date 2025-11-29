#typecasting = the process of converting a value of one data type to another
#esplicita
name = "Marco"
age = 15
gpa = 7.3
student = True

print(type(name))
print(type(age))
print(type(gpa))
print(type(student))

age = float(age)
print(type(age))

gpa = int(gpa)
print(type(gpa))

student = str(student)
print(type(student))

age = bool(age)
print(age)

#implicita
x = 2
y = 2.0

x = x / y

print (x)