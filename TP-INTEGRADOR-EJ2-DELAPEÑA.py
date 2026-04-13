usuario_ok = "alumno"
clave_ok = "python123"
max_intentos = 3
intentos = 0
eleccion = -1
clave_check = False


while intentos < max_intentos:
    usuario = input("Ingresa tu usuario: ")
    clave = input("Ingresa tu clave: ")

    if usuario == usuario_ok and clave == clave_ok:
        print("¡Bienvenido!")
        intentos = 0 
        while eleccion != 4:
            print("1. Ver estado inscripcion")
            print("2. Cambiar clave")
            print("3. Mensaje motivacional")
            print("4. Salir")
            eleccion = int(input("Elige una opcion: "))
            if eleccion == 1:
                print("Inscripto")
            elif eleccion == 2:
                while clave_check == False: 
                    nueva_clave1 = input("Ingresa tu nueva clave: ")
                    nueva_clave2 = input("Confirma tu nueva clave: ")
                    if nueva_clave1 == nueva_clave2 and len(nueva_clave1) >= 6:
                        clave_ok = nueva_clave1
                        print("Clave cambiada con éxito.")
                        clave_check = True
                    else:
                        print("Las claves no coinciden o la nueva clave no cumple con los requisitos.")
            elif eleccion == 3:
                print("Vamo arriba")
        break
    else:
        intentos += 1
        print(f"Usuario o clave incorrectos. Intento {intentos} de {max_intentos}.")

if(intentos == max_intentos):
    print("Cuenta bloqueada.")

