nombre = []
edad = []
while True:
      print("--- MENU PRINCIPAL ---")
      print("1.- Insertar  ")
      print("2.- Modificar por posicion")
      print("3.-  Buscar ")
      print("4.- Recorrer")
      print("5.- Ordenar ")
      print("6.- Eliminar por posicion")
      print("7.- Mostrar")
      print("8.- Salir")

      opcion = input("SELECCIONA UNA OPCION: ")

      if opcion == "1":
            print("Que dato quieres insertar: ")
            while True:
      
             print("1.- Nombre   ")
             print("2.- Edad ")

             opcion = input("SELECCIONA UNA OPCION: ")

             if opcion == "1":
                   nom = input ("Ingresa el nombre: ")
                   nombre.append(nom)
                   print("El nombre a sido agregado correctamente")

                   break
             elif opcion == "2":
                   ed = int( input ("Ingresa la edad: "))
                   edad.append(ed)
                   print("La edad a sido agregado correctamente")

                   break
             else:
                 print("VALOR INCORRECTO")

              
              
      elif opcion == "2":
            print("Que dato quieres modificar ")
            while True:
      
             print("1.- Nombre   ")
             print("2.- Edad ")

             opcion = input("SELECCIONA UNA OPCION: ")

             if opcion == "1":
                  posicion = int(input("Ingresa la posicion que se quiere modificar: "))
                  nuevo = input("ingresa el nuevo valor: ")
                  nombre[posicion]=nuevo
                  print("El nombre se ha modificado correctamente. ")  

                  break
             elif opcion == "2":
                  posicion1 = int(input("Ingresa la posicion que se quiere modificar: "))
                  nuevo1 = input("ingresa el nuevo valor: ")
                  edad[posicion1]=nuevo1
                  print("La edad se ha modificado correctamente. ")  

                  break
             else:
                 print("VALOR INCORRECTO")
                 

      elif opcion == "3":
            print("Que dato quieres buscar ")
            while True:
      
             print("1.- Nombre   ")
             print("2.- Edad ")

             opcion = input("SELECCIONA UNA OPCION: ")

             if opcion == "1":
                  posicion2 = int(input("Ingresa la posicion del nombre que quieres buscar: "))
                  print(nombre[posicion2])
                  break
             elif opcion == "2":
                  posicion3 = int(input("Ingresa la posicion de la edad que quieres buscar: "))
                  print(edad[posicion3])

                  break
             else:
                 print("VALOR INCORRECTO")
                          
            
      elif opcion == "4":
            print("Que dato quieres recorrer ")
            while True:
      
             print("1.- Nombre   ")
             print("2.- Edad ")

             opcion = input("SELECCIONA UNA OPCION: ")

             if opcion == "1":
                  for i in range(len(nombre)):
                    print("La posicion es: ",i)
                    print("El nombre es: ",nombre[i])

                  break

             elif opcion == "2":
                  for i in range(len(edad)):
                    print("La posicion es: ",i)
                    print("La edad es: ",edad[i])                 

                  break
             else:
                 print("VALOR INCORRECTO")        
             
      elif opcion == "5":        
            print("Que dato quieres  ordenar ")
            while True:
      
             print("1.- Nombre   ")
             print("2.- Edad ")

             opcion = input("SELECCIONA UNA OPCION: ")

              
             if opcion == "1":
                 nombre.sort()
                 print("Se a ordenado  correctamente")

                 break
             elif opcion == "2":
                 edad.sort()
                 print("Se a ordenado  correctamente")

                 break
             else:
                 print("VALOR INCORRECTO")                
                                     
      elif opcion == "6":
            print("Que dato quieres eliminar")
            while True:
      
             print("1.- Nombre   ")
             print("2.- Edad ")

             opcion = input("SELECCIONA UNA OPCION: ")

             if opcion == "1":
                 valor2 = int(input("Ingresa la posicion que quieres eliminar: "))
                 nombre.pop(valor2)
                 print("El nombre se a eliminado ")

                 break
             elif opcion == "2":
                 valor1 = int(input("Ingresa la posicion que quieres eliminar: "))
                 edad.pop(valor1)
                 print("La edad se a eliminado ")  

                 break
             else:
                  print("VALOR INCORRECTO")                          
      elif opcion == "7":
            print("Que dato quieres  Mostrar ")
            while True:
      
             print("1.- Nombre   ")
             print("2.- Edad ")

             opcion = input("SELECCIONA UNA OPCION: ")

              
             if opcion == "1":
                 print(nombre)

                 break  
             elif opcion == "2":
                 print(edad)   

                 break
             else:
                print("VALOR INCORRECTO")       
      elif opcion == "8":            
            print("HAS SALIDO CORRECTAMENTE")
            break
      else:
          print("Datos Incorrectos")

          #fatima martinez santiago