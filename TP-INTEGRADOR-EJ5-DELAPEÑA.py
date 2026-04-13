nombre = ""
while not nombre.isalpha():
    nombre = input("Nombre del Gladiador: ")
    if not nombre.isalpha():
        print("Error: Solo se permiten letras.")

vida_gladiador = 100
vida_enemigo = 100
pociones = 3
ataque_pesado_base = 15
ataque_enemigo_base = 12

while vida_gladiador > 0 and vida_enemigo > 0:
    print(f"\n{nombre} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

    opcion = ""
    while True:
        opcion = input("Opción: ")
        if opcion.isdigit():
            if opcion in ["1", "2", "3"]:
                break
            else:
                print("Error: Elige 1, 2 o 3.")
        else:
            print("Error: Ingrese un número válido.")

    if opcion == "1":
        dano_final = float(ataque_pesado_base)
        if vida_enemigo < 20:
            dano_final = ataque_pesado_base * 1.5
        vida_enemigo -= int(dano_final)
        print(f"Atacaste al enemigo por {dano_final} puntos de daño")

    elif opcion == "2":
        for i in range(3):
            vida_enemigo -= 5
            print(" > Golpe conectado por 5 de daño")

    elif opcion == "3":
        if pociones > 0:
            vida_gladiador += 30
            if vida_gladiador > 100:
                vida_gladiador = 100
            pociones -= 1
        else:
            print("No quedan pociones")

    if vida_enemigo > 0:
        vida_gladiador -= ataque_enemigo_base
        print(f"El enemigo te atacó por {ataque_enemigo_base} puntos")

if vida_gladiador > 0:
    print(f"VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")