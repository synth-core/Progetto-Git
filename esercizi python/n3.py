password_corretta = "python123"
password = input("Inserisci la password: ")

while password != password_corretta:
    print("Password errata!")
    password = input("Inserire nuovamente la password: ")
    
print("Accesso consentito!")