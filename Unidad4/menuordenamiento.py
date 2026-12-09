
def merge_sort(lista):
    if len(lista) > 1:
        mitad = len(lista) // 2
        izquierda = lista[:mitad]
        derecha = lista[mitad:]
        merge_sort(izquierda)
        merge_sort(derecha)

        i = j = k = 0
        while i < len(izquierda) and j < len(derecha):
            if izquierda[i] < derecha[j]:
                lista[k] = izquierda[i]
                i += 1
            else:
                lista[k] = derecha[j]
                j += 1
            k += 1

        while i < len(izquierda):
            lista[k] = izquierda[i]
            i += 1
            k += 1

        while j < len(derecha):
            lista[k] = derecha[j]
            j += 1
            k += 1

def quicksort(lista, inicio, fin):
    if inicio < fin:
        pivote = lista[fin]
        i = inicio - 1

        for j in range(inicio, fin):
            if lista[j] <= pivote:
                i += 1
                lista[i], lista[j] = lista[j], lista[i]

        lista[i + 1], lista[fin] = lista[fin], lista[i + 1]
        p = i + 1

        quicksort(lista, inicio, p - 1)
        quicksort(lista, p + 1, fin)


numeros = [int(x) for x in input("ingresa los numeros separados por espacio: ").split()]

while True:
    print("-- MENU PRINCIPAL --")
    print("1.- Burbuja")
    print("2.- Seleccion")
    print("3.- Inserccion")
    print("4.- Mergesor/mezcla")
    print("5.- Quicksort")
    print("6.- Salir")

    opcion = input("SELECCIONA UNA OPCION: ")

    if opcion == "1":

        for i in range(len(numeros)):
            for j in range(len(numeros) - 1):
                if numeros[j] > numeros[j + 1]:
                    aux = numeros[j]
                    numeros[j] = numeros[j + 1]
                    numeros[j + 1] = aux

        print("lista ordenada: ", numeros)

    elif opcion == "2":
        for i in range(len(numeros)):
            menor = i
            for j in range(i + 1, len(numeros)):
                if numeros[j] < numeros[menor]:
                    menor = j

            aux = numeros[i]
            numeros[i] = numeros[menor]
            numeros[menor] = aux

        print("lista ordenada: ", numeros)
        break 

    elif opcion == "3":

        for i in range(1, len(numeros)):
            actual = numeros[i]
            j = i - 1
            while j >= 0 and numeros[j] > actual:
                numeros[j + 1] = numeros[j]
                j -= 1
            numeros[j + 1] = actual

        print("lista ordenada: ", numeros)
        break 

    elif opcion == "4":

        merge_sort(numeros)
        print("Lista ordenada: ", numeros)
        break

    elif opcion == "5":

        quicksort(numeros, 0, len(numeros) - 1)
        print("lista ordenada: ", numeros)
        break

    elif opcion == "6":
        print("Has salido")
        break

    else:
        print("Datos incorrectos")

#fatima martinez santiago