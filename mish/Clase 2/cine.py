import os, time
while True:
    nombre = input("ingrese su nombre: ")
    if str.isalpha(nombre) == True:
        break
    else:
        print(f"dato ingresado erroneamente favor reintente: ")
        time.sleep(1)
nombre.title()
while True:
    try:
        edad = int(input(f"ingrese la edad: "))
        if True and edad<100:
            break
        else:
            print(f"dato correspondiente a edad incorrecta reintente")
    except ValueError:
        print(f"dato correspondiente a edad incorrecta reintente")
        time.sleep(1)
if edad >= 18:
    print(f"Nombre: {nombre}\nPuede ingresar al cine")
else:
    print(f"Nombre: {nombre}\nNo puede ingresar al cine")
    
def saludar():
    print(f"hola")