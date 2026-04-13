# EJ 1

nombre = ""
productos = 0
total = 0
total_con_descuento = 0

while nombre == "":
    nombre = input("Ingresa tu nombre: ")
    if nombre == "" or not nombre.isalpha():
        print("Nombre erroneo")
        nombre = ""
print(f"Hola {nombre}! Por favor, ingresa cantidad de productos")

while productos == 0:
    productos = input("Cantidad de productos: ")
    if not productos.isdigit() or int(productos) <= 0:
        print("La cantidad de productos debe ser un numero entero positivo. Por favor, ingresa una cantidad valida.")
        productos = 0

print(f"La cantidad de productos que ingresaste es: {productos}")

for i in range (1, int(productos) + 1):
    producto = int(input(f"Ingresa el precio del producto {i}: "))
    if(producto > 0):
        
        total += producto
        print("¿Tiene descuento?")
        respuesta = ""
        while respuesta == "":
            respuesta = input().upper()
            if respuesta == "S":
                descuento = 10
                precio_final = producto - (producto * (descuento / 100))
                print(f"El precio final del producto {i} con descuento es: {precio_final}")
                total_con_descuento += float(precio_final)
            elif respuesta == "N":
                print(f"El precio final del producto {i} sin descuento es: {producto}")
                total_con_descuento += float(producto)
            else:
                print("Respuesta no valida. Por favor, ingresa 'S' o 'N'.")
                respuesta = ""

print(f"El total sin descuento es: {total}")
print(f"El total con descuento es: {total_con_descuento:.2f}")
print(f"El ahorro fue de: {total - total_con_descuento:.2f}")
print(f"Promedio por producto: {total_con_descuento / int(productos):.2f}")