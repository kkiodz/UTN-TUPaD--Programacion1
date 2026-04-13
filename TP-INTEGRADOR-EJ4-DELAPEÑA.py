energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0

agente = ""
while not agente.isalpha():
    agente = input("Ingrese el nombre del agente (solo letras): ")
    if not agente.isalpha():
        print("Error: El nombre debe contener solo letras.")

print(f"\n¡Bienvenido, Agente {agente}!")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not (alarma and tiempo <= 3):
    print(f"ESTADO: Energía [{energia}] | Tiempo [{tiempo}] | Cerraduras [{cerraduras_abiertas}/3]")
    print(f"Código Parcial: '{codigo_parcial}'")
    if alarma:
        print("ALARMA ACTIVA (Bloqueo inminente si el tiempo llega a 3 o menos)")

    print("ACCIONES:")
    print("1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energía, -3 tiempo)")
    print("3. Descansar (+15 energía, -1 tiempo)")
    
    opcion = ""
    while not opcion.isdigit() or opcion not in ["1", "2", "3"]:
        opcion = input("Seleccione una acción (1-3): ")

    if opcion == "1":
        forzar_seguidas += 1
        energia -= 20
        tiempo -= 2
        
        if forzar_seguidas == 3:
            print("\nLa cerradura se trabó por forzar repetidamente! ALARMA.")
            alarma = True
        else:
            if energia < 40 and not alarma:
                print("\nRiesgo de alarma por baja energía")
                num = ""
                while not num.isdigit() or int(num) not in [1, 2, 3]:
                    num = input("Elija un número de seguridad (1-3): ")
                
                if int(num) == 3:
                    alarma = True
                    print("Activaste los sensores, alarma encendida.")

            if not alarma or (alarma and forzar_seguidas < 3):
                cerraduras_abiertas += 1
                print("\nLograste abrir una cerradura")

    elif opcion == "2":
        forzar_seguidas = 0
        energia -= 10
        tiempo -= 3
        
        for i in range(1, 5):
            print(f"Procesando bit {i}... {i*25}%")
            codigo_parcial += "A"
        
        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("\nHACKEO EXITOSO El sistema cedió y abrió una cerradura.")
                # Opcional: podrías resetear el código_parcial aquí si quieres que el hackeo sea repetible
                codigo_parcial = "" 
            else:
                print("\nEl panel ya está totalmente vulnerado.")

    elif opcion == "3":
        forzar_seguidas = 0  # Corta la racha
        tiempo -= 1
        
        ganancia = 15
        if alarma:
            print("\nDescanso bajo el sonido de la alarma (-10 extra).")
            ganancia -= 10
        
        energia += ganancia
        if energia > 100:
            energia = 100
        print(f"\nHas descansado, tu energía subió a {energia}.")

if cerraduras_abiertas >= 3:
    print(f"¡VICTORIA! El Agente {agente} ha vaciado la bóveda.")
elif alarma and tiempo <= 3:
    print("DERROTA: El sistema se bloqueó por la alarma. Estás atrapado.")
elif energia <= 0:
    print("DERROTA: Te desplomaste por agotamiento.")
elif tiempo <= 0:
    print("DERROTA: Se acabó el tiempo. Los refuerzos llegaron.")
