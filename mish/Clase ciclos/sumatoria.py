import os

os.system("cls")

acumulador = 0
def sumnatoria():
    try:
        num = int(input("ingrese un numero\n"))
        for x in range (num+1):
            print(x)
            acumulador = x + acumulador
        print(acumulador)
    except:
        print("...")