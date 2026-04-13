import os

os.system("cls")

kongtador = 0
cont = 0
pesimist = 0

for x in range(5):
    while True:
        try:
            num = int(input(f"ingrese un numero para guardar en la pos. ({x+1})\n"))
            if num > 0:
                cont +=1
                break
            elif num < 0:
                pesimist +=1
                break
            else:
                kongtador +=1
                break
        except:
            print("...")
print(f"cantidad de numeros positivos = {cont}\n")
print(f"cantidad de numeros negativos = {pesimist}\n")
print(f"cantidad de numeros iguales a 0 =  {kongtador}\n")