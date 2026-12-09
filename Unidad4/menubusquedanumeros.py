
while True:
    print("-- MENU PRINCIPAL --")
    print("1.- Secuencial lineal")
    print("2.- Binaria")
    print("3.- Interpolacion")
    print("4.- Salto")
    print("5.- Exponencial")
    print("6.- Salir")

    opcion = input("SELECCIONA UNA OPCION: ")

    if opcion == "1":

        numeros = [int(x) for x in input("Ingresa los numeros separados por espacio: ").split()]

        buscar = int(input("Ingresa el numero a buscar: "))
        encontrado = False

        for i in range(len(numeros)):
            if numeros[i] == buscar:
                print("Numero encontrado en la posicion: ", i)  # i hace el recorrido
                encontrado = True
                break
        if encontrado == False:
            print("Numero no encontrado")


    elif opcion == "2":

        numeros1 = [int(x) for x in input("Ingresa los numeros separados por espacio: ").split()]

        buscar1 = int(input("Ingresa el numero a buscar: "))
        inicio = 0
        fin = len(numeros1) - 1
        encontrado1 = False

        while inicio <= fin:
            medio = (inicio + fin) // 2

            if numeros1[medio] == buscar1:
                print("Numero encontrado en la posicion: ", medio)
                encontrado1 = True
                break
            elif buscar1 < numeros1[medio]:
                fin = medio - 1
            else:
                inicio = medio + 1
        if encontrado1 == False:
            print("Numero no encontrado")


    elif opcion == "3":

        numeros2 = [int(x) for x in input("Ingresa los numeros separados por espacio: ").split()]
        buscar2 = int(input("Ingresa el numero a buscar: "))

        inicio2 = 0
        fin2 = len(numeros2) - 1

        while inicio2 <= fin2 and buscar2 >= numeros2[inicio2] and buscar2 <= numeros2[fin2]:
            if numeros2[inicio2] == numeros2[fin2]:
                pos = inicio2
            else:
                pos = inicio2 + ((buscar2 - numeros2[inicio2]) *
                (fin2 - inicio2) // (numeros2[fin2] - numeros2[inicio2]))
            if numeros2[pos] == buscar2:
                print("Numero encontrado en la posicion: ", pos)
                break
            elif numeros2[pos] < buscar2:
                inicio2 = pos + 1
            else:
                fin2 = pos - 1
        else:
            print("Numero no encontrado")


    elif opcion == "4":

        import math

        numeros = [int(x) for x in input("Ingresa los numeros separados por espacio: ").split()]
        buscar = int(input("Ingresa el numero a buscar: "))

        n = len(numeros)
        salto = int(math.sqrt(n))

        inicio = 0
        fin = salto

        while inicio < n and numeros[min(fin, n)-1] < buscar:
            inicio = fin
            fin += salto
            if inicio >= n:
                break
        for i in range(inicio, min(fin, n)):
            if numeros[i] == buscar:
                print("Numero encontrado: ", i)
                break
        else:
            print("Numero no encontrado")


    elif opcion == "5":

        numeros = [int(x) for x in input("Ingresa los numeros separados por espacio: ").split()]
        buscar = int(input("Ingresa el numero a buscar: "))
        n = len(numeros)
        indice = -1

        if n > 0 and numeros[0] == buscar:
            indice = 0

        else:
            i = 1

            while i < n and numeros[i] <= buscar:
                i = i * 2  # indice recorriendo 2 x 2
            inicio = i // 2  # busqueda binaria
            fin = min(i, n-1)

            while inicio <= fin:
                medio = (inicio + fin) // 2  # busqueda binaria
                if numeros[medio] == buscar:
                    indice = medio
                    break
                elif numeros[medio] < buscar:
                    inicio = medio + 1
                else:
                    fin = medio - 1

        print("Indice encontrado: ", indice)

        if indice != -1:  # diferente
            print("Numero encontrado en el indice: ", indice)
        else:
            print("Numero no encontrado")


    elif opcion == "6":

        print("Has salido")
        break

    else:
        print("Datos incorrectos")
#fatima martinez santiago