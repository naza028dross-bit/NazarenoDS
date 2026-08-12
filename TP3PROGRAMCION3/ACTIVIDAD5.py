"""Conversor de Monedas
Funciones:
peso_a_dolar()
dolar_a_peso()"""

def peso_a_dolar(peso):
    #pesos a dolar
    return peso / 1500

def dolar_a_peso(dolar):
    #dolar a peso
    return dolar * 1500

opcion = 0
while opcion != 3:
    print("Programa para pasar de dolar a pesos y peso a dolar")
    print("1_ peso a dolar")
    print("2_ dolar a peso")
    print("3_ salir del programa")
    opcion = int(input("opcion >>> "))

    if opcion == 1:
        peso=float(input("Monto en peso >>> "))
        plata=peso_a_dolar(peso)
        print(f"los {peso:.2f} peso a dolar son : US${plata:.2f}")

    elif opcion == 2:
        dolar=float(input("Monto en dolar >>> "))
        plata=dolar_a_peso(dolar)
        print(f"Los {dolar:.2f} dolares a peso son : ARG${plata:.2f}")

    elif opcion == 3:
        print("Salir del programa")

    else:
        print("opcion invalida")