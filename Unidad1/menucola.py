colan = []
cola1 = []
colac = []
while True:
 print("-----MENU PRINCIPAL-----")
 print("1.-Insetar  ")



 opcion = input("SELECCIONA UNA OPCION: ")

              
 if opcion == "1":
    while True:
      print("--- MENU INSERTAR ---")
      print("1.- Agregar Cola Nombres  ")
      print("2.- Agregar Cola Numeros")
      print("3.- Agregar Cola Colores")


      opcion = input("SELECCIONA UNA OPCION: ")

              
      if opcion == "1":
          capacidadn = int(input("ingresa la capacidad: "))
          for i in range(capacidadn):
            nombre = input("ingresa un nombre: ")
            colan.append(nombre)
          print(colan)      

      elif opcion == "2":    
         capacidad1 = int(input("ingresa la capacidad: "))
         for i in range(capacidad1):
            numero = int(input("ingresa un numero: "))
            cola1.append(numero)
         print(cola1)      
      elif opcion == "3":    
          capacidadc = int(input("ingresa la capacidad: "))
          for i in range(capacidadc):
            color = input("ingresa un color: ")
            colac.append(color)
          print(colac)      
          break
      else:
         print("VALOR INCORRECTO")

         #fatima martinez santiago