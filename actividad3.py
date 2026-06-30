"""Solicitar números hasta ingresar cero
Calcular:
•	Cantidad de números
•	Suma total
•	Promdedio

Debe utilizar:
•	WHILE
•	ACUMULADOR
"""
contador=0
suma_total=0
while True:
    numero=float(input("Programa para sacar cantiadad, suma total y promedio \n Ingrese un numero: "))
    if numero==0:
        break
    suma_total+=numero
    contador+=1

print(f"Cantidad de numeros ingresados es: {contador}")
print(f"El resultado de la suma total de los numeros ingresados: {suma_total}")
print(f"promedio de los numeros ingresados: {suma_total/contador}")
