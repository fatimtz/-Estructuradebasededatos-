while True:
      print("---MENU PRINCIPAL---")
      print("1.-Calificaciones")
      print("2.-Productos")
      print("3.-Estudiantes")
      print("4.-Peliculas")
      print("5.-Lista de canciones")

      opcion = input("SELECCIONA UNA OPCION: ")

      if opcion == "1":
            calificaciones = []
            for i in range(6):
                cal = int(input ("Ingresa la calificacion: "))
                calificaciones.append(cal)

            print("Las calificaciones son: ",calificaciones)

    
            calnue = int(input("Ingresa la nueva calificacion: "))
            posicion1 = int(input("Que posicion deseas modificar: "))

            calificaciones[posicion1] = calnue
            print("las calificaciones modificadas son: ", calificaciones)

            print("Calificaciones indivuduales: ")
            for calificacion in calificaciones:
                print (calificacion)


      elif opcion == "2":
           productos = []
           for i in range(10):
             producto = input ("Ingresa un producto: ")
             productos.append(producto)
           print("Los productos son: ",productos)
           print("productos resgistrados en la lista es: ")
           for producto in productos:
            print(producto)
        
      elif opcion == "3":
          estudiantes = []
          for i in range(10):
            nombre = input ("Ingresa el nombre del estudiante: ")
            estudiantes.append(nombre)
          print("Los nombres de los estudiantes son ",estudiantes)
          nuevo = input("Ingresa un nuevo estudiante: ")
          posi = int(input("Ingresa la posicion donde quieres al nuevo estudiante: "))
          estudiantes.insert(posi,nuevo)
         
          print("Los estudiantes finales son: ",estudiantes)
      elif opcion == "4":
         peliculas = []
         for i in range(10):
                peli = input ("Ingresa el nombre de la pelicula: ")
                peliculas.append(peli)
         print(peliculas)

         nuevo1 = input("Ingresa otra pelicula: ")
         posicion = int(input("Ingresa la posicion donde lo quieras guardar: "))
         peliculas.insert(posicion,nuevo1)
 
         print("Las peliculas son: ",peliculas)
         for pelicula in peliculas:
          print(pelicula)
      elif opcion == "5":
         canciones = []
         while True:
           print("---CREA TU LISTA DE CANCIONES---")
           print("1.- Agregar un valor al arreglo")
           print("2.- Elimina un valor en el arreglo")

           opcion = input("SELECCIONA UNA OPCION: ")

           if opcion == "1":
              for i in range(10):
               music = input ("Agrega una cancion: ")
               canciones.append(music)
              print("Tu lista de musica es: ",canciones)

           elif opcion == "2":
               for i in range(10):
                 music = input ("Agrega una cancion: ")
                 canciones.append(music)
               print("Tu lista de musica es: ",canciones)
               valor = int(input("Ingresa el valor que quieres eliminar: "))
               canciones.pop(valor)
               print("Tu lista de musica es: ",canciones)

         
               break
      else:
          print("VALOR INCORRECTO")



#fatima martinez santiago