import os

os.system("cls")
#
# while( input != True):
#
#     try: 
#
#         numero = float (input("Ingrese un numero: "))
#
#         numero2 = float (input("ingrese otro numero: "))
#
#     except:
#
#         float (input("El valor ingresado no es numerico, ingrese nuevamente:"))
#
# resultado = numero+numero2
#
# print(resultado)
#

nombre = input(f"ingrese su nombre: \n").title()
print(f"su nombre es {nombre}")
region = input("ingrese su region de residencia: \n").upper()
print(f"su region registrada es {region}")
