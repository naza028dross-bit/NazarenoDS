"""Tabla de Multiplicar Modular
Crear una función:
tabla(numero)
Debe mostrar la tabla del número recibido.
Ejemplo:
Entrada:
5
Salida:
5 x 1 = 5
5 x 2 = 10
...
5 x 10 = 50"""


def funcion_tabla (a):
    print(f"Tabla de Multiplicar del {a}")
    for i in range(1,11):
        print(f"{a} x {i} = {a*i}")
    return "Finalizado"
print("Programa para mostrar la tabla de un numero")
numero = int(input("Introduce un numero: \n>>> "))

print(funcion_tabla(numero))