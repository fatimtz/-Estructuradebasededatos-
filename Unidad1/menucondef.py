estudiantes = []
def agregar ():
    nuevo = input("Ingresa un estudiante: ")
    estudiantes.append(nuevo)
    print("El estudiante se ha agregado correctamente. ")

def insertar ():
    nuevo1 = input("Ingresa un estudiante: ")
    posicion = int(input("Ingresa la posicion que se quiere insertar: "))
    estudiantes.insert(posicion,nuevo1)
    print("El estudiante se ha agregado correctamente. ")

def modificar():
    posicion1 = int(input("Ingresa la posicion que se quiere modificar: "))
    nuevo2 = input("ingresa el nuevo valor: ")
    estudiantes[posicion1]=nuevo2
    print("El estudiante se ha modificado correctamente. ")   

def eliminar ():
    posicion2 = int(input("Ingresa la posicion que quieres eliminar: "))
    estudiantes.pop(posicion2)
    print("El estudiante se ha eliminado correctamente. ") 

def eliminar1 ():
    nombre = input("Ingresa el nombre del estudiante que quieres eliminar: ")  
    estudiantes.remove(nombre)  
    print("El estudiante se ha eliminado correctamente. ") 

def recorrer():
    for i in range(len(estudiantes)):
      print("la posicion es: ",i)
      print("El estudiante  es: ",estudiantes[i])

def ordenar ():
    estudiantes.sort()
    print(estudiantes)
  
def ordenar1 ():
    estudiantes.sort(reverse=True)
    print(estudiantes)

def mostrar():
    print("La lista de estudiantes es: ",estudiantes)

while True:
    print("-----MENU PRINCIPAL-----")
    print("1.-Agregar un nuevo estudiante")
    print("2.-Insertar un nuevo estudiante")
    print("3.-Modificar un estudiante")
    print("4.-Elimina un estudiantes por posicion")
    print("5.-Elimina un estudiante por nombre")
    print("6.-Recorrido de estudiantes")
    print("7.-Ordenar en orden alfabetico")
    print("8.-Ordenar en orden descendiente")
    print("9.-Mostrar estudiantes")

    opcion = input("SELECCIONA UNA OPCION: ")
    

    if opcion == "1":
        agregar ()

    elif opcion == "2":
        insertar ()

    elif opcion == "3":
       modificar()

    elif opcion == "4":
        eliminar ()

    elif opcion == "5":
        eliminar1 ()

    elif opcion == "6":
        recorrer()

    elif opcion == "7":
        ordenar ()

    elif opcion == "8":
        ordenar1 ()

    elif opcion == "9":
        mostrar()

        break
    else:
      print("VALOR INCORRECTO")

      #fatima martinez santiago