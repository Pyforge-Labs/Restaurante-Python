users = [
    {"luiscarlos@gmail.com": "Contraseña1"},
    {"mazo@gmail.com": "Contraseña1"},
    {"luisa@gmail.com": "Contraseña1"},
    {"andres@gmail.com": "Contraseña1"},
    {"maluma@gmail.com": "Contraseña1"},
]

# Esto no se si copila

salir = False

while salir == False:

    print("1. Iniciar sesion")
    print("2. Salir")
    print("3. Registrarse")

    opcion = input("Elige una opcion: ")

    if opcion == "1":

        email = input("Email: ")
        password = input("Password: ")

        numbersOfTrys = 0

        if numbersOfTrys == 4:
            print("Tu cuenta ah sido bloquada")
            salir = True

        while numbersOfTrys < 4:

            if users[email] == False:
                print("Ese correo no existe")
                print("Ingresa otra vez")
                break

            # Unico que se mantiene en el mismo loop de numbersOfTrys
            elif users[email] != password:
                numbersOfTrys += 1
                print("Esa contraseña es incorrecta")
                print("Intento numero:", numbersOfTrys)
                print("Intenta de nuevo")
                password = input("Password: ")

            else:
                print("Sesion iniciada")
                salir = True
                break

    elif opcion == "2":
        salir = True

    elif opcion == "3":

        email = input("Nuevo email: ")
        password = input("Password: ")

        while users[email] == True:
            print("Ese usuario ya existe")
            email = input("Ingresa otro correo: ")
            password = input("Password: ")

        users.append({email: password})