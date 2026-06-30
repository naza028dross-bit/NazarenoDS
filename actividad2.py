""""Solicitar 20 números enteros.
Informar: Cantidad de pares / Cantidad de pares
Debe utilizar : WHILE / CONTADOR"""
lista=[]
contador=0
lista_pares=[]
lsita_impares=[]

while True:
    num=int(input(f"programa para sacar 20 numeros enteros y sabes si es par o impar \n Porfavor ingresar los 20 numeros {contador+1}/20\n"
                  f"porfavor ingrese el nuemro >>> : "))
    contador=contador+1
    lista.append(num)

    if num%2==0:
        lista_pares.append(num)

    else:
        lsita_impares.append(num)

    if contador == 20:
        break

print(f"Numeros Imgresados : \n{lista}")
print(f"Numeros pares son : \n{lista_pares}")
print(f"Numeros impares son : \n{lsita_impares}")
