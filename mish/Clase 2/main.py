import os
from cine import saludar
os.system("cls")
print(f"Bienvenido al sistema de ingreso:")
user = input("ingrese su usuario") 
password = int(input("ingrese su contraseña"))
if user !="admin" or password !=1234:
    print(f"Acceso denegado\nIntente nuevamente")
else:
    print(f"Acceso concedido")