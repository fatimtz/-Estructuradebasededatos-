cola1 = []

cola2 = []

cola3 = []

capacidad = 0


while True:
    print("Que operación deseas realizar")
    print("1.- Agregar")
    print("2.- Eliminar")
    print("3.- Salir")

    opcion = input("SELECCIONA UNA OPCION: ")

    if opcion == "1":

        while True:
            print("A que cola quieres agregar datos")
            print("1.- Cola 1")
            print("2.- Cola 2")
            print("3.- Cola 3")
            print("4.- Salir")

            opcion = input("SELECCIONA UNA OPCION: ")

            if opcion == "1":

                capacidad = int(input("Ingresa cuantos nombres deseas agregar: "))

                for i in range(capacidad):
                    nombre = input("Ingresa un nombre: ")
                    cola1.append(nombre)

                print("Cola 1:", cola1)
                break

            elif opcion == "2":

                capacidad = int(input("Ingresa cuantos telefonos deseas agregar: "))

                for i in range(capacidad):
                    telefono = input("Ingresa un telefono: ")
                    cola2.append(telefono)

                print("Cola 2:", cola2)
                break

            elif opcion == "3":

                capacidad = int(input("Ingresa cuantas edades deseas agregar: "))

                for i in range(capacidad):
                    edad = input("Ingresa una edad: ")
                    cola3.append(edad)

                print("Cola 3:", cola3)
                break

            elif opcion == "4":
                break

            else:
                print("VALOR INCORRECTO")


    elif opcion == "2":
        print("Eliminar")


    elif opcion == "3":
        break


    else:
        print("VALOR INCORRECTO")

        #fatima martinez santiago