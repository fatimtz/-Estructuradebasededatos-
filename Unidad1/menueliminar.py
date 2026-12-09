canciones = []
while True:
      print("---MENU PRINCIPAL---")
      print("1.- Agregar un valor al arreglo")
      print("2.- Elimina un valor en el arreglo")

      opcion = input("SELECCIONA UNA OPCION: ")

      if opcion == "1":
         for i in range(10):
             music = input ("Agrega una cancion: ")
             canciones.append(music)
         print("Tu lista de musica es: ",canciones)

      elif opcion == "2":
          valor = int(input("Ingresa el valor que quieres eliminar: "))
          canciones.pop(valor)
          print("Tu lista de musica es: ",canciones)

          break
      else:
          print("VALOR INCORRECTO")

          #fatima martinez santiago