mi_pila= []


  #siestállena
def isempty(mi_pila):
     return len (mi_pila)==0

#parainsertar
def push( mi_pila, elemento):
   mi_pila.append(elemento)  #insertar
   print ("Apilado", elemento)

#paraeliminar
def pop(mi_pila):
    if isempty(mi_pila):
        print  ("La pila está vacia, no se puede eliminar")
        return None 
    return mi_pila.pop()


#para ver la cima
def peek(mi_pila):
    if isempty(mi_pila):
        return "Esta vacia no hay datos"
    return mi_pila[-1]


def tamaño(mi_pila):
    return len(mi_pila)


while True:
    print("----- MENU PRINCIPAL -----")
    print("1.- Empty/Vacía")
    print("2.- Push/Insertar")
    print("3.- Pop/Eliminar")
    print("4.- Peek/Qué elemento está en la cima")
    print("5.- Tamaño")
    print("6.- Mostrar pila")
    print("7.- Salir")

    opcion = input("SELECCIONA UNA OPCIÓN: ")

    if opcion == "1":
        print("¿La pila está vacía?", isempty(mi_pila))

    elif opcion == "2":
        elemento = input("Ingresa los datos: ")
        push(mi_pila, elemento)

    elif opcion == "3":
        eliminado = pop(mi_pila)
        if eliminado is not None:
            print("Elemento eliminado:", eliminado)

    elif opcion == "4":
        print("La cima es:", peek(mi_pila))

    elif opcion == "5":
        print("Tamaño de la pila:", tamaño(mi_pila))

    elif opcion == "6":
        print("La pila es:", mi_pila)

    elif opcion == "7":
        print("Has salido")
        break

    else:
        print("Datos incorrectos")


#fatima martinez santiago