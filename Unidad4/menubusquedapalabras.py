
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

        palabras = input("Ingresa las palabras en orden alfabetico, separadas por un espacio: ")
        buscar = input("Ingresa la palabra a buscar: ")
        n2 = palabras.split()
        encontrado = False

        for i in range(len(n2)):
            if n2[i] == buscar:
                print("Palabra encontrada en la posicion: ", i)
                encontrado = True
                break
        if encontrado == False:
            print("Palabra no encontrada")


    elif opcion == "2":

        palabras1 = input("Ingresa las palabras en orden alfabetico separadas por espacio: ")
        buscar1 = input("Ingresa la palabra a buscar: ")
        n3 = palabras1.split()

        inicio = 0
        fin = len(n3) - 1
        encontrado1 = False

        while inicio <= fin:
            medio = (inicio + fin) // 2

            if n3[medio] == buscar1:
                print("Palabra encontrada en la posicion: ", medio)
                encontrado1 = True
                break
            elif buscar1 < n3[medio]:
                fin = medio - 1
            else:
                inicio = medio + 1
        if encontrado1 == False:
            print("Palabra no encontrada")


    elif opcion == "3":

        palabras = ["arbol", "carlos", "pedro"]
        buscar = input("Ingresa una palabra a buscar: ")

        inicio = 0
        fin = len(palabras) - 1

        while inicio <= fin and buscar >= palabras[inicio] and buscar <= palabras[fin]:
            var_inicio = ord(palabras[inicio][0])
            var_fin = ord(palabras[fin][0])
            var_buscar = ord(buscar[0])

            if var_fin == var_inicio:
                pos = inicio
            else:
                pos = inicio + ((var_buscar-var_inicio)*(fin - inicio) // (var_fin-var_inicio))
            if palabras[pos] == buscar:
                print("Palabra encontrada en la posicion: ", pos)
                break
            elif palabras[pos] < buscar:
                inicio = pos + 1
            else:
                fin = pos - 1

        else:
            print("Palabra no encontrada")


    elif opcion == "4":

        import math

        palabras3 = input("Ingresa las palabras en orden alfabetico separadas por espacio: ")
        lista = palabras3.split()
        buscar = input("Ingresa la palabra a buscar: ")

        n = len(lista)
        salto = int(math.sqrt(n))

        inicio = 0
        fin = salto

        while inicio < n and lista[min(fin, n)-1] < buscar:
            inicio = fin
            fin += salto
            if inicio >= n:
                break
        for i in range(inicio, min(fin, n)):
            if lista[i] == buscar:
                print("Palabra encontrada: ", i)
                break
        else:
            print("Palabra no encontrada")


    elif opcion == "5":

        n1 = input("Ingresa las palabras en orden alfabetico: ")
        palabras = n1.split()
        buscar = input("Ingresa la palabra a buscar: ")

        n = len(palabras)
        indice = -1

        if n > 0 and palabras[0] == buscar:
            indice = 0
        else:
            i = 1

            while i < n and palabras[i] <= buscar:
                i = i * 2
            inicio = i // 2
            fin = min(i, n - 1)

            while inicio <= fin:
                medio = (inicio + fin) // 2
                if palabras[medio] == buscar:
                    indice = medio
                    break
                elif palabras[medio] < buscar:
                    inicio = medio + 1
                else:
                    fin = medio - 1

        print("Indice encontrado: ", indice)

        if indice != -1:
            print("Palabra encontrada en el indice: ", indice)
        else:
            print("Palabra no encontrada")


    elif opcion == "6":

        print("Has salido")
        break

    else:
        print("Datos incorrectos")
#fatima martinez santiago