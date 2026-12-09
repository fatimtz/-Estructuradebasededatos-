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
        print (pila)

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


#Dinamica 

mi_pila= []


  #siestállena
def isempty(mi_pila):
     return len (mi_pila)==0

#parainsertar
def pushdi( mi_pila, elemento):
   mi_pila.append(elemento)  #insertar
   print ("Apilado", elemento)

#paraeliminar
def popdi(mi_pila):
    if isempty(mi_pila):
        print  ("La pila está vacia, no se puede eliminar")
        return None 
    return mi_pila.pop()


#para ver la cima
def peekdi(mi_pila):
    if isempty(mi_pila):
        return "Esta vacia no hay datos"
    return mi_pila[-1]


def tamaño(mi_pila):
    return len(mi_pila)


while True:
    print("----- MENU PRINCIPAL -----")
    print("1.- Pila Estatica")
    print("2.- Pila Dinamica")
    print("3- Salir")

    opcion = input("SELECCIONA UNA OPCION: ")

    if opcion == "1":
  
        while True:

            print("---- Pila Estatica -----")
            print("1.- Agregar")
            print("2.- Cima")
            print("3.- La pila esta llena?")
            print("4.- La pila esta vacia?")
            print("5.- Eliminar")
            print("6.- Salir")

            opcion = input("SELECCIONA UNA OPCION: ")

            if opcion == "1":
                elemento = input("Ingresa los datos: ")
                push(elemento)

            elif opcion == "2":
              
              print ("La cima es: ",peek())


            elif opcion == "3":
               print("¿La pila esta llena? ", isFull())

            elif opcion == "4":
        
                print("¿La pila esta vacia? ",isEmpty())

            elif opcion == "5":
                 pop()

            elif opcion == "6":
               print ("Haz salido")
               break
            else:
                 print ("Datos incorrectos")

    elif opcion == "2":
  
             while True:
            
                        print("---- Pila Dinamica---")
                        print("1.- Agregar")
                        print("2.- Tamaño")
                        print("3.- La pila esta vacia?")
                        print("4.- Cima")
                        print("5.- Eliminar")
                        print("6.- Salir")
            
                        opcion = input("SELECCIONA UNA OPCION: ")
            
                        if opcion == "1":
                         elemento = input("Ingresa los datos: ")
                         pushdi(mi_pila, elemento)

                        elif opcion == "2":
                         print("Tamaño de la pila:", tamaño(mi_pila))

                        elif opcion == "3":
                         print("¿La pila está vacía?", isempty(mi_pila))

                        elif opcion == "4":  
                          print("La cima es:", peekdi(mi_pila))
                          
                        elif opcion == "5":  
                         eliminado = popdi(mi_pila)
                         if eliminado is not None:
                            print("Elemento eliminado:", eliminado)

                            
                        elif opcion == "6":
                          print ("Haz salido")
                          break
                        else:
                          print ("Datos incorrectos")


    elif opcion == "3":
  
      print ("Haz salido")
      break 
    else:
     print ("Datos incorrectos")

     #fatima martinez santiago