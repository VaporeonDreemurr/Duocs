import os 

os.system("cls")
def tablita():
    try:
        num = int(input("ingrese un numero\n"))
        for x in range (1, 11):
            print(f"{num}x{x} = {num*x}")
    except:
        print("...")