capacidad = 4
cola = []

def enqueue(elemento):
    global cola

    if len(cola) == capacidad:
        print("Isfull! Error! No puedes agregar", elemento)
    else:
        cola.append(elemento)
        print("Añadido", elemento)


def dequeue():
    global cola

    if len(cola) == 0:
        print("Is empty! Está vacía, no puedes eliminar")
    else:
        eliminado = cola.pop(0)
        print("El eliminado es:", eliminado)


def mostrar_extremos():
    if len(cola) == 0:
        print("Is empty! La cola está vacía")
    else:
        print("El primer elemento es:", cola[0])
        print("El último elemento es:", cola[-1])


while True:
    print("¿Qué operación deseas realizar?")
    print("1.- Agregar (Enqueue)")
    print("2.- Extremos")
    print("3.- Eliminar")
    print("4.- Mostrar")
    print("5.- Salir")

    opcion = input("SELECCIONA UNA OPCIÓN: ")

    if opcion == "1":

        dato = input("Ingresa datos separados por espacio: ")
        elementos_dato = dato.split()

        for elemento in elementos_dato:
            enqueue(elemento)

        print(cola)

    elif opcion == "2":

        mostrar_extremos()

    elif opcion == "3":

        dequeue()

    elif opcion == "4":

        print("La cola es:", cola)

    elif opcion == "5":

        print("Has salido")
        break

    else:

        print("Datos incorrectos")

        #fatima martinez santiago