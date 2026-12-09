capacidad_maxima = 5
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
      
     elementoE = pila.pop()
     print("Se ha eliminado correctamente " ,elementoE )
     return elementoE

def peek():
     if isEmpty():
        print ("La pila esta vacia, no hay elemento en la cima: ")
        return None
     else:
        return pila[-1]


while True:
    print(" -- MENU PRINCIPAL --")
    print("1.-  Ingresar")
    print("2.- ¿La pila está vacia?")
    print("3.- ¿La pila está llena")
    print("4.- Cima de la pila")
    print("5.-  Eliminar")
    print("6.-  Mostrar")
    print("7.-  Salir")

    opcion = input("SELECCIONA UNA OPCION: ")

    if opcion == "1":
        elemento = input ("Ingresa los datos: ")
        push(elemento)

    elif opcion == "2":
  
       print("¿La pila esta vacia? ",isEmpty())
    
    elif opcion == "3":
        print("¿La pila esta llena? ",isFull())

    elif opcion == "4":
        print ("La cima es: ",peek())
        
    elif opcion == "5":
        pop()

    elif opcion == "6":
        
         print("La pila es: ",pila)
         
    elif opcion == "7":
        print ("Haz salido")
        break
    else:
        print ("Datos incorrectos")
        #fatima martinez santiago
        