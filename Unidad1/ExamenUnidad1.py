nombreestatica = []
datonombre = []
nombre = []
def nombred():

 nombres = int(input("Ingresa cuantos nombres deseas agregar: "))
 for i in range(nombres):
   no = input("Ingresa el nombre: ")
   nombre.append(no)

correoestatica = []
datocorreo = []
correo = []
def correos():
 can = int(input("Ingresa cuantos correos deseas agregar: "))
 for i in range(can):
    co = input("Ingresa el correo: ")
    correo.append(co)


while True:
 print("-----MENU PRINCIPAL-----")
 print("1.-Elementos  ")
 print("2.-Estructura  ")


 opcion = input("SELECCIONA UNA OPCION: ")

              
 if opcion == "1":
    while True:
      print("--- MENU ELEMENTOS ---")
      print("1.- Agregar  ")
      print("2.- Modificar por posicion")
      print("3.- Eliminar ")
      print("4.- Ordenar (A-Z)")

      opcion = input("SELECCIONA UNA OPCION: ")

              
      if opcion == "1":
            while True:
              print("Que deseas Agregar")
              print("1.- Nombre  ")
              print("2.- Correo")

              opcion = input("SELECCIONA UNA OPCION: ")
              
                            
              if opcion == "1":
                   nom = input ("Ingresa el nombre: ")
                   datonombre.append(nom)
                   print("El nombre a sido agregado correctamente", datonombre)
                   break

              elif opcion == "2":
                   corr = input ("Ingresa el correo: ")
                   datocorreo.append(corr)
                   print("El correo a sido agregado correctamente", datocorreo)
                   break
              else:
                   print("VALOR INCORRECTO")
   
      elif opcion == "2":
            while True:
              print("Que deseas Modificar")
              print("1.- Nombre  ")
              print("2.- Correo")

                                 
              opcion = input("SELECCIONA UNA OPCION: ")
              
                            
              if opcion == "1":
                  posicion = int(input("Ingresa la posicion que se quiere modificar: "))
                  nuevo = input("ingresa el nuevo valor: ")
                  datonombre[posicion]=nuevo
                  print("El nombre se ha modificado correctamente ",datonombre)  
                  break

              elif opcion == "2":
                  posicion1 = int(input("Ingresa la posicion que se quiere modificar: "))
                  nuevo1 = input("ingresa el nuevo valor: ")
                  datocorreo[posicion1]=nuevo1
                  print("El correo se ha modificado correctamente ",datocorreo)  
                  break
              else:
                   print("VALOR INCORRECTO")

      if opcion == "3":
            while True:
              print("Que deseas Eliminar")
              print("1.- Nombre  ")
              print("2.- Correo")

                                 
              opcion = input("SELECCIONA UNA OPCION: ")
              if opcion == "1":
                 valor1 = int(input("Ingresa la posicion que quieres eliminar: "))
                 datonombre.pop(valor1)
                 print("El nombre se a eliminado ",datonombre)
                 break


              elif opcion == "2":
                 valor2 = int(input("Ingresa la posicion que quieres eliminar: "))
                 datocorreo.pop(valor2)
                 print("El correo se a eliminado ",datocorreo)
                  
  
                 break
              else:
                   print("VALOR INCORRECTO")              

      if opcion == "4":
            while True:
              print("Que deseas Ordenar")
              print("1.- Nombre  ")
              print("2.- Correo")

                                 
              opcion = input("SELECCIONA UNA OPCION: ")
              if opcion == "1":
                 datonombre.sort()
                 print("Se a ordenado correctamente ", datonombre)
                 break


              elif opcion == "2":
                 datocorreo.sort()
                 print("Se a ordenado correctamente ", datocorreo)            
                  
  
                 break
              else:
                print("VALOR INCORRECTO")          
      break                 
 elif opcion == "2":
     while True:
      print("--- MENU ESTRUCTURA ---")
      print("1.- Estatica  ")
      print("2.- Dinamica")
     

      opcion = input("SELECCIONA UNA OPCION: ")

              
      if opcion == "1":
            while True:
              print("Que datos deseas agregar (ESTATICA) ")
              print("1.- Nombre  ")
              print("2.- Correo")   

              opcion = input("SELECCIONA UNA OPCION: ")
              
                            
              if opcion == "1":
                 capacidad = int(input("Ingresa la capacidad de datos que deseas: "))
                 print("Los nombres son: ",nombreestatica)

                 numero = int(input("Ingresa cuantos nombres quieres agregar: "))
                 for i in range(numero):


                  if len(nombreestatica) < capacidad: 
                    nombre1 = input("Ingresa un nuevo nombre: ")
                    nombreestatica.append(nombre1)
                  else:
                     print("No hay lugar disponible")
                 break    
              elif opcion == "2":                     
                 capacidad1 = int(input("Ingresa la capacidad de datos que deseas: "))
                 print("Los correos son: ",correoestatica)

                 numero1 = int(input("Ingresa cuantos correos quieres agregar: "))
                 for i in range(numero1):


                  if len(correoestatica) < capacidad: 
                    correo1 = input("Ingresa un nuevo nombre: ")
                    correo.append(correo1)
                  else:
                     print("No hay lugar disponible")  
                  break
              else:
                 print("VALOR INCORRECTO")   
              break         
      elif opcion == "2":
            while True:
              print("Que datos deseas agregar (DINAMICA) ")
              print("1.- Nombre  ")
              print("2.- Correo")   

              opcion = input("SELECCIONA UNA OPCION: ")                                   
              if opcion == "1":
                 nombred()
                 print(nombre)
          
                 while True:
                   print("Quieres agregar mas  ")    
                   print("1.-Si  ")
                   print("2.- No")
   
                   opcion = input("SELECCIONA UNA OPCION: ")
   
                   if opcion == "1":
                     nombred()
                     print(nombre)
                     break
                   elif opcion == "2":
                     print(nombre)
                     break
                   else:
                      print("VALOR INCORRECTO")
                 break   
              elif opcion == "2":
                  correos()
                  print(correo)
         
                  while True:
                      print("Quieres agregar mas  ")    
                      print("1.-Si  ")
                      print("2.- No")
   
                      opcion = input("SELECCIONA UNA OPCION: ")
   
                      if opcion == "1":
                         correos()
                         print(correo)
                         break
                      elif opcion == "2":
                         print(correo)
                         break
                      else:
                       print("VALOR INCORRECTO")  
                  break
              else:
                 print("VALOR INCORRECTO")
            break
      break 
                                                
 else:
    print("VALOR INCORRECTO")                        


    #fatima martinez santiago