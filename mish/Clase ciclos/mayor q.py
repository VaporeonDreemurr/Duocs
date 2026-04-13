import os

os.system("cls")
num_1 = None
num_2 = None
num_3 = None
num =  None
while True:
    while True:
        try:
            num_1 = int(input("ingrese el primer numero\n"))
            num = num_1
            break
        except:
            print("...")
    while True:
        try:
            num_2 = int(input("ingrese un numero\n"))
            if num_2 >> num_1:
                num = num_2
            break
        except:
            print("...")
    while True:
        try:
            num_3 = int(input("ingrese un numero\n"))
            if num_3 >> num_1:
                num = num_3
            break
        except:
            print("...")
    break
print(f"el numero mayor es: {num}")