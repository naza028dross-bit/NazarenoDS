"""Generar todas las tablas de multiplicar desde el 1 al 10."""

print("Progrma para mostrar las tablas del 1 al 10")
numero=1
while (numero<11):
    print(f"\nLa tabla del {numero}")
    for i in range(1,11):
        print(f"{numero} x {i}: {numero*i}")

    numero+=1