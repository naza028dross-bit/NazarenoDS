"""Sistema de Notas
Funciones obligatorias:
cargar_notas()
calcular_promedio()
mostrar_estado()
Estado:
• Promociona
• Regular
• Librew"""


def cargar_notas(nota, lista_notas):
    """Agrega una nueva nota a la lista."""
    lista_notas.append(nota)
    return lista_notas


def calcular_promedio(lista_notas):
    """Calcula y devuelve el promedio de las notas."""
    # Prevenimos un error de división por cero si la lista está vacía
    if len(lista_notas) == 0:
        return 0

    # Python tiene funciones integradas que facilitan este cálculo
    promedio = sum(lista_notas) / len(lista_notas)
    return promedio


def mostrar_estado(lista_notas):
    """Evalúa el promedio y muestra el estado del alumno."""
    if len(lista_notas) == 0:
        print("Error: No hay notas cargadas para evaluar.")
        return

    promedio = calcular_promedio(lista_notas)
    print(f"Promedio actual: {promedio:.2f}")

    # Escala ajustada a los estándares típicos (puedes modificarla si lo necesitas)
    if promedio < 4:
        print("Estado: Libre")
    elif promedio < 7:
        print("Estado: Regular")
    else:
        print("Estado: Promociona")


# --- Programa Principal ---
nota_total = []
opcion = 0

while opcion != 4:
    print("   Sistema de Notas   \n")
    print("1- Cargar notas")
    print("2- Calcular promedio")
    print("3- Mostrar estado")
    print("4- Salir")

    opcion = int(input("Introduce una opción: \n>>> "))

    if opcion == 1:
        print("\n[ Cargar Notas ]")
        nueva_nota = int(input("Introduce una nota: \n>>> "))
        nota_total = cargar_notas(nueva_nota, nota_total)
        print("Nota cargada con éxito.")

    elif opcion == 2:
        print("\n[ Calcular Promedio ]")
        print(f"suma total de {nota_total}\n"
              f"total = {sum(nota_total)}")
        if len(nota_total) == 0:
            print("Aún no hay notas cargadas.")
        else:
            promedio = calcular_promedio(nota_total)
            print(f"El promedio es: {promedio:.2f}")

    elif opcion == 3:
        print("\n[ Mostrar Estado ]")
        mostrar_estado(nota_total)

    elif opcion == 4:
        print("\nGracias por usar el programa.")

    else:
        print("\nOpción inválida. Por favor, intenta de nuevo.")