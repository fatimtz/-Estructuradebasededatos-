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


n = input("Ingresa los datos separados por espacio: ")
palabras = n.split()
print ("Lista ordenada: ", palabras)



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

        for i in range(len(palabras)):
            for j in range(len(palabras) - 1):
                if palabras[j] > palabras[j + 1]:
                    aux = palabras[j]
                    palabras[j] = palabras[j + 1]
                    palabras[j + 1] = aux

        print("lista ordenada: ", palabras)

    elif opcion == "2":
        for i in range(len(palabras)):
            menor = i
            for j in range(i + 1, len(palabras)):
                if palabras[j] < palabras[menor]:
                    menor = j

            aux = palabras[i]

            palabras[i] = palabras[menor]
            palabras[menor] = aux

        print("lista ordenada: ", palabras)
        

    elif opcion == "3":

        for i in range(1, len(palabras)):
            actual = palabras[i]
            j = i - 1
            while j >= 0 and palabras[j] > actual:
                palabras[j + 1] = palabras[j]
                j -= 1
            palabras[j + 1] = actual

        print("lista ordenada: ", palabras)
        

    elif opcion == "4":

        merge_sort(palabras)
        print("Lista ordenada: ", palabras)
        

    elif opcion == "5":

        quicksort(palabras, 0, len(palabras) - 1)
        print("lista ordenada: ", palabras)
        

    elif opcion == "6":
        print("Has salido")
        break

    else:
        print("Datos incorrectos")

#fatima martinez santiago