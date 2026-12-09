alumnos = []
while True:
      print("--- MENU PRINCIPAL ---")
      print("1.- Agregar alumno")
      print("2.- Insertar alumno")
      print("3.- Eliminar alumno por nombre")
      print("4.- Eliminar alumno por posicion")
      print("5.- Mostrar alumno")
      print("6.- Buscar alumno")
      print("7.- Salir")

      opcion = input("SELECCIONA UNA OPCION: ")

      if opcion == "1":
            nombre = input ("Ingresa el nombre del alumno: ")
            alumnos.append(nombre)
            print("El alumno a sido agregado correctamente")
      elif opcion == "2":
            posicion = int(input("Ingresa la poscion en la que quieres agregar: "))
            nombreI = input("Ingresa el nombre del alumno: ")
            alumnos.insert(posicion,nombreI) 
            print("El alumno a sido insertado correctamente")
      elif opcion == "3":
            eli= input("Ingresa la posicion del del alumno que deseas eliminar: ")
            alumnos.remove(eli)
            print("El alumno a sido eliminado correctamente")
      elif opcion == "4":
            valor = int(input("Ingresa la posicion del alumno que quieres eliminar: "))
            alumnos.pop(valor)
            print("El alumno a sido eliminado correctamente")
      elif opcion == "5":        
            print("Tu lista de alumnos es: ",alumnos)  
      elif opcion == "6":
            poscion1 = int(input("Ingresa la posicion del alumno que quieres buscar: "))
            print(alumnos[poscion1])
      elif opcion == "7":
            print("HAS SALIDO CORRECTAMENTE")
            break
      else:
          print("Datos incorrectos")

          #fatima martinez santiago