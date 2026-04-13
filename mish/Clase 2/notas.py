import os, time
print(f"bienvenid@ a su sistema de notas")
while True:
    nombre = input("ingrese su nombre: ").title()
    if str.isalpha(nombre) == True:
        break
    else:
        print(f"dato ingresado erroneamente favor reintente: ")
        time.sleep(2)
nombre.title()
while True:
    try:
        nota = float(input(f"ingrese la nota: "))
        if nota <=7 and nota >=1 :
            break
        else:
            print(f"dato de la nota es incorrecto reintente")
    except ValueError:
        print(f"dato de la nota es incorrecto reintente")
        time.sleep(2)
time.sleep(6)
print("calculando.......")
time.sleep(4)
if nota >= 4:
    print(f"Nombre: {nombre}\nAprobado")
else:
    print(f"Nombre: {nombre}\nReprobado")