"""Sistema Bancario Modular
Funciones:
ver_saldo()
depositar()
extraer()
transferir()
menu()
Restricciones:
• No permitir saldo negativo.
• Validar montos.
• Utilizar funciones para todas las operaciones."""
"""saldo=0"""

def ver_saldo(saldo):
    print(f"Saldo disponible: {saldo:.2f}")

def depositar(saldo,deposito):
    return saldo + deposito

def extraer(saldo,extraer):
    return saldo - extraer


def tranferir(saldo,transferir):
    return saldo - transferir

def menu():
    opcion = 0
    saldo = 0
    while True:
        print("sistema Bancario Modular")
        print("1_ ver saldo")
        print("2_ depositar")
        print("3_ extraer")
        print("4_ transferir")
        print("5_ salir")

        opcion=int(input("OPCION: "))

        if opcion == 1:
            print("ver Saldo")
            if (saldo == 0):
                print("saldo en 0, porfavor ingresen un monto")
            else:
                ver_saldo(saldo)


        elif opcion == 2:
            print("Depositar saldo")
            nuevo_saldo=float(input("Ingresa un nuevo deposito: "))
            saldo=depositar(saldo,nuevo_saldo)
            print("Monto ingresado")

        elif opcion == 3:
            print("Extraer saldo")
            nuevo_saldo=float(input("extraer un nuevo monto: "))
            if nuevo_saldo>saldo:
                print("No se pude hacer la extracion,No se puede dejar el saldo en negativo.")
            else:
                print(f"Monto extarido de {nuevo_saldo:.2f} ")
                saldo=extraer(saldo,nuevo_saldo)

        elif opcion == 4:
            print("Tranferir saldo")
            nuevo_saldo=float(input("Transferir un nuevo monto: "))
            if nuevo_saldo<saldo:
                print("No se pude hacer la extracion,No se puede dejar el saldo en negativo.")
            else:
                print(f"Monto tranferido {nuevo_saldo:.2f}")
                saldo=tranferir(saldo,nuevo_saldo)

        elif opcion == 5:
            print("Salir del programa")
            break

        else:
            print("Opcion invalida")

menu()