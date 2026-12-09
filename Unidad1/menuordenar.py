print("Ingresa los datos")
numeros = []
for i in range(5):
     num = int(input ("Agrega un numero: "))
     numeros.append(num)

print("///////////////////")
palabras= []
for i in range(5):
     letras = input ("Agrega una palabra: ")
     palabras.append(letras)


while True:
      print("---MENU ORDENAR---")
      print("1.-Numeros de menor a mayor")
      print("2.-Numeros de mayor a menor")
      print("3.-Palabras de la A a la Z")
      print("4.-Palabras de la Z a la A")
      

      opcion = input("SELECCIONA UNA OPCION: ")

      if opcion == "1":
         numeros.sort()
         print("Los numeros de menor a mayor son: ")
         print(numeros)
      
      elif opcion == "2":
           print("Los numeros de mayor a menor  son: ")
           numeros.sort(reverse=True)
           print(numeros)

      elif opcion == "3":
            palabras.sort()
            print("Las palabras de la A a la Z son: ")
            print(palabras)

      elif opcion == "4":
            palabras.sort(reverse=True)
            print("Las palabras de la Z a la A son: ")
            print(palabras)

            break
      else:
         print("VALOR INCORRECTO")


         #fatima martinez santiago