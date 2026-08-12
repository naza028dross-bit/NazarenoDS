"""Calculadora Modular
Desarrollar las funciones:
sumar()
restar()
multiplicar()
dividir()

Requisitos:
• Cada operación debe estar en una función independiente.
• Debe existir un menú principal.
• No se permite repetir código.
"""


def funcion_suma(a,b):
    return a+b

def funcion_restar(a,b):
    return a-b

def funcion_multiplicar(a,b):
    return a*b

def funcion_dividir(a,b):
    if b == 0:
        return "No se pude dividir en 0"
    return a/b

print("Este es un programa para calcular numeros")
opcion=0
num1=float
num2=float

while True:
    print("Menu")
    print("1_ Suma")
    print("2_ Restar")
    print("3_ Multiplicar")
    print("4_ Dividir")
    print("5_ salir")

    opcion=int(input("dame un apcion: "))

    if (opcion==1):
        num1=float(input("Dame el primer numero:\n>>> "))
        num2=float(input("Dame el segundo numero:\n>>> "))
        print(f"Resultado: {funcion_suma(num1,num2)}")

    elif (opcion==2):
        num1=float(input("Dame el primer numero:\n>>> "))
        num2=float(input("Dame el segundo numero:\n>>> "))
        print(f"Resultado: {funcion_restar(num1,num2)}")

    elif (opcion==3):
        num1=float(input("Dame el primer numero:\n>>> "))
        num2=float(input("Dame el segundo numero:\n>>> "))
        print(f"Resultado: {funcion_multiplicar(num1,num2)}")

    elif (opcion==4):
        num1=float(input("Dame el primer numero:\n>>> "))
        num2=float(input("Dame el segundo numero:\n>>> "))
        print(f"Resultado: {funcion_dividir(num1,num2)}")

    elif (opcion==5):
        print("Gracias por usar el programa")
        break

    else:
        print("opcion invalida")
