print("Programa que simula un cajero automático")
saldo = 100000.00
opcion = 0  # Inicializamos en 0 para que entre al bucle

while opcion != 4:
    print("\nMENU")
    print("1) Ver saldo disponible")
    print("2) Depositar saldo")
    print("3) Extraer saldo")
    print("4) Salir")

    opcion = int(input("\nIngresa una opcion: "))

    if opcion == 1:
        print(f"\nSaldo disponible: ${saldo:.2f}")# mostar :.2f para mostrar siempre los dos decimales

    elif opcion == 2:
        print(f"\nSaldo actual: ${saldo:.2f}")# mostrar :.2f para mostrar siempre los dos decimales
        nuevosaldo = float(input("Ingresa el monto a depositar:\n>>> "))

        if nuevosaldo > 0:
            saldo += nuevosaldo
            print("Depósito exitoso.")
        else:
            print("Error: Debes ingresar una cantidad mayor a 0.")

    elif opcion == 3:
        print(f"\nSaldo actual: ${saldo:.2f}")# mostrar :.2f para mostrar siempre los dos decimales
        sacar = float(input("Ingresa el monto a extraer:\n>>> "))

        # control para que la cuenta NUNCA quede en 0 ni en negativo
        if sacar >= saldo:
            print("Error: No puedes dejar tu cuenta en 0 ni con saldo negativo. Por favor ingresa otro monto.")
        elif sacar <= 0:
            print("Error: Debes ingresar una cantidad mayor a 0.")
        else:
            saldo -= sacar
            print("Extracción exitosa.")

    elif opcion == 4:
        print("\nGracias por usar el sistema.")

    else:
        print("\nOpción no válida. Por favor, intenta de nuevo.")