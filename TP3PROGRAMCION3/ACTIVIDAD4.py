"""Conversor de Temperaturas
Funciones:
celsius_a_fahrenheit()
fahrenheit_a_celsius()"""


def celsius_a_fahrenheit(celsius):
    """Convierte grados Celsius a Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_a_celsius(fahrenheit):
    """Convierte grados Fahrenheit a Celsius."""
    return (fahrenheit - 32) * 5 / 9

opcion = 0

while opcion != 3:
    print("\n--- Programa para pasar grados ---")
    print("1_ Pasar de Celsius a Fahrenheit")
    print("2_ Pasar de Fahrenheit a Celsius")
    print("3_ Salir")

    opcion = int(input("\nIngresa una opción: "))

    if opcion == 1:
        grado = float(input("\nIngresa los grados Celsius: "))
        resultado = celsius_a_fahrenheit(grado)
        print(f"{grado}°C equivalen a {resultado:.2f}°F")

    elif opcion == 2:
        grado = float(input("\nIngresa los grados Fahrenheit: "))
        resultado = fahrenheit_a_celsius(grado)
        print(f"{grado}°F equivalen a {resultado:.2f}°C")

    elif opcion == 3:
        print("\nGracias por usar el programa.")

    else:
        print("\nOpción inválida. Por favor, intenta de nuevo.")