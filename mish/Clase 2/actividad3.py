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

while True:
    try:
        edad = int (input(f"ingrese su edad: "))
        if True:
            break
    except ValueError:
        print(f"dato incorrecto reintente")
        time.sleep(1)
nombre = nombre.title()
print(f"El nombre es: {nombre}\nLa edad es: {edad}")