"""Desarrollar un programa que muestre la tabla de multiplicar de un número ingresado por teclado. Debe utilizar: FOR - RANGE
No debe utilizar: LISTAS - FUNCIONES"""

numero=int(input("Programa para sacar la tabla de un numero:\ningresa numero >>> "))

for i in range(1,11):
    print(f"{numero} x {i} = {numero*i}")

