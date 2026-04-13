import os
os.system("cls")
print(f"Bienvenido al Programa de Registro Duoc.\nRecuerde ingresar todos sus datos correctamente de lo contrario debera ingresar todos nuevamente")
estudiante=[0]*6
for x in estudiante: 
        try:
            if x == 0:
                estudiante[0] = input("Por favor ingrese su nombre: ").title()
                x=x+1
            if x == 1:
                estudiante[1] = int(input("Confirme su Edad(Numero Entero): "))
                x=x+1
            if x == 2:
                estudiante[2] = float(input("Ingrese su estatura(en metros hasta la centesima): "))
                x=x+1
            if x == 3:
                estudiante[3] = input("Comente su asignatura Favorita: ").title()
                x=x+1
            if x == 4:
                estudiante[4] = int(input("ingrese un valor ENTERO : "))
                x=x+1
            if x == 5:
                estudiante[5] = int(input("ingrese otro valor ENTERO : "))
        except ValueError:
            print("el dato ingresado es erroneo favor reintente.")
print(f"el estudiante ingresado tiene los siguientes datos:")
if len(estudiante)==6:
    print(f"El dato ingresado para nombre es:  {estudiante[0]}")
    print(f"El dato ingresado para edad es: {estudiante[1]}")    
    print(f"El dato ingresado para estatura es: {estudiante[2]}")    
    print(f"El dato ingresado para asignatura es: {estudiante[3]}")    
    sum= estudiante[4]+estudiante[5]
    print(f"la suma de los numeros ingresados es: {sum}" )
    prom=float(sum)/2   
    print(f"El promedio de los numeros ingresados es: {prom}")