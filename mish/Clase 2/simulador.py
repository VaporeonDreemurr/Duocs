import os, time, string
os.system("cls")

print(f"este es un captcha basico: ")
while True:
    nombre = input("ingrese su nombre: ")
    if str.isalpha(nombre) == True:
        break
    else:
        print(f"dato ingresado erroneamente favor reintente: ")
        time.sleep(1)

time.sleep(2)

product = input("ingrese que producto comprara")

while True:
    try:
        precio = float(input(f"ingrese el precio: "))
        if True:
            break
    except ValueError:
        print(f"dato del precio incorrecto reintente")
        time.sleep(1)
        
while True:
    try:
        cantidad = int(input(f"ingrese la cantidad: "))
        if True:
            break
    except ValueError:
        print(f"dato de la cantidad es incorrecta reintente:")
        time.sleep(1)
nombre = nombre.title()
total = precio * float(cantidad)
print(f"El nombre del cliente es: {nombre}\: {precio}")