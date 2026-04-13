nombre_operador = ""
nombre_cliente = ""
opcion = ""
lunes1 = ""
lunes2 = "jorge"
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""


while nombre_operador == "":
    nombre_operador = input("Ingrese nombre operador: ")
    if nombre_operador.isalpha():
        print(f"Hola, {nombre_operador}, por favor selecciona una opción del menu")
    else:
        print("ERROR: Nombre erróneo")
        nombre = ""

while opcion != "5": 
    print("\n1. Reservar turno\n2. Cancelar turno\n3. Ver agenda del dia\n4. Ver resumen general\n5. Cerrar sistema")
    opcion = input("Ingrese el número de la opción deseada: ")
    if opcion == "1":
        print("Opción 1: Reservar turno")
        while True:

            while nombre_cliente == "":
                nombre_cliente = input("Ingrese el nombre del cliente: ")
                if not nombre_cliente.isalpha():
                    print("ERROR: Nombre erróneo")
                    nombre_cliente = ""
            
            dia = input("Ingrese el día para reservar el turno (1.Lunes/2.Martes): ").lower()
            if dia == "lunes":
                if lunes1 == "":
                    print("Turno reservado para Lunes, horario 8:00-9:00")
                    lunes1 = nombre_cliente
                elif lunes2 == "":
                    print("Turno reservado para Lunes, horario 9:00-10:00")
                    lunes2 = nombre_cliente
                elif lunes3 == "":
                    print("Turno reservado para Lunes, horario 10:00-11:00")
                    lunes3 = nombre_cliente
                elif lunes4 == "":
                    print("Turno reservado para Lunes, horario 11:00-12:00")
                    lunes4 = nombre_cliente
                else:
                    print("No hay turnos disponibles para Lunes.")
                break
            elif dia == "martes":
                if martes1 == "":
                    print("Turno reservado para Martes, horario 8:00-9:00")
                    martes1 = nombre_cliente
                elif martes2 == "":
                    print("Turno reservado para Martes, horario 9:00-10:00")
                    martes2 = nombre_cliente
                elif martes3 == "":
                    print("Turno reservado para Martes, horario 10:00-11:00")
                    martes3 = nombre_cliente
                else:
                    print("No hay turnos disponibles para Martes.")
                break
            else:
                print("Día no válido, por favor ingrese Lunes o Martes.")

    elif opcion == "2":
        print("Opción 2: Cancelar turno")
        nombre_cliente_cancelar = input("Ingrese el nombre del cliente para cancelar el turno: ")
        if nombre_cliente_cancelar == lunes1:
            print("Turno cancelado")
            lunes1 = ""
        elif nombre_cliente_cancelar == lunes2:
            print("Turno cancelado")
            lunes2 = ""
        elif nombre_cliente_cancelar == lunes3:
            print("Turno cancelado")
            lunes3 = ""
        elif nombre_cliente_cancelar == lunes4:
            print("Turno cancelado")
            lunes4 = ""
        elif nombre_cliente_cancelar == martes1:
            print("Turno cancelado")
            martes1 = ""
        elif nombre_cliente_cancelar == martes2:
            print("Turno cancelado")
            martes2 = ""
        elif nombre_cliente_cancelar == martes3:
            print("Turno cancelado")
            martes3 = ""
        else:
            print("Cliente no encontrado o turno no reservado.")
    elif opcion == "3":
        print("Opción 3: Ver agenda del dia")
        dia_agenda = input("Ingrese el día para ver la agenda (1.Lunes/2.Martes): ").lower()
        if dia_agenda == "lunes":
            print("Agenda para Lunes:")
            print(f"8:00-9:00: {lunes1 if lunes1 else 'Disponible'}")
            print(f"9:00-10:00: {lunes2 if lunes2 else 'Disponible'}")
            print(f"10:00-11:00: {lunes3 if lunes3 else 'Disponible'}")
            print(f"11:00-12:00: {lunes4 if lunes4 else 'Disponible'}")
        elif dia_agenda == "martes":
            print("Agenda para Martes:")
            print(f"8:00-9:00: {martes1 if martes1 else 'Disponible'}")
            print(f"9:00-10:00: {martes2 if martes2 else 'Disponible'}")
            print(f"10:00-11:00: {martes3 if martes3 else 'Disponible'}")
        else:
            print("Día no válido, por favor ingrese Lunes o Martes.")

    elif opcion == "4":
        print("Opción 4: Ver resumen general")
        print("Los turnos disponibles son:")
        print(f"Lunes: {lunes1 if lunes1 else 'Disponible'}, {lunes2 if lunes2 else 'Disponible'}, {lunes3 if lunes3 else 'Disponible'}, {lunes4 if lunes4 else 'Disponible'}")
        print(f"Martes: {martes1 if martes1 else 'Disponible'}, {martes2 if martes2 else 'Disponible'}, {martes3 if martes3 else 'Disponible'}")
        print("El día con más turnos reservados es: ")
        if (lunes1 != "") + (lunes2 != "") + (lunes3 != "") + (lunes4 != "") > (martes1 != "") + (martes2 != "") + (martes3 != ""):
            print("Lunes")
        elif (martes1 != "") + (martes2 != "") + (martes3 != "") > (lunes1 != "") + (lunes2 != "") + (lunes3 != "") + (lunes4 != ""):
            print("Martes")
        else:
            print("Ambos días tienen la misma cantidad de turnos reservados.")
    elif opcion == "5":
        print("Cerrando sistema...")
    else:
        print("Opción no válida, por favor intente nuevamente.")
