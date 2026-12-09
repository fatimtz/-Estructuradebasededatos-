capacidad_maxima = int(input("Ingresa la capacidad: "))
pila = []


def isEmpty():
    return len(pila) == 0

def isFull():
    return len(pila) == capacidad_maxima

def push(elemento):
    if isFull():
        print("No se pueden agregar elementos")
    else:
        pila.append(elemento)
        print("Se agrego correctamente el elemento")

def pop():
    if isEmpty():
        print("No se puede eliminar nada")
        return None
    else:
        elementoE = pila.pop()
        print("Se a eliminado correctamente " ,elementoE )
        return elementoE

def peek():
    if isEmpty():
        print ("La pila esta vacia, no hay elemento en la cima: ")
        return None
    else:
        return pila[-1]


while True:
    print("----- MENU PRINCIPAL -----")
    print("1.- Empty/vacia")
    print("2.- Full/Llena")
    print("3.- Push/Insertar")
    print("4.- Pop/Eliminar")
    print("5.- Peek/Que elemento está en la cima")
    print("6.- Mostrar pila")
    print("7.- Salir")

    opcion = input("SELECCIONA UNA OPCION: ")

    if opcion == "1":
  
       print("¿La pila esta vacia? ",isEmpty())
    
    elif opcion == "2":
        print("¿La pila esta llena? ", isFull())

    elif opcion == "3":
        elemento = input ("Ingresa los datos: ") 
        push(elemento)

    elif opcion == "4":
        pop()

    elif opcion == "5":
        print ("La cima es: ",peek())

    elif opcion == "6":
        
         print("La pila es: ",pila)
         
    elif opcion == "7":
        print ("Haz salido")
        break
    else:
        print ("Datos incorrectos")

        #fatima martinez santiago