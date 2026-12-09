
while True:
    print("-- MENU PRINCIPAL DE TIENDA ABARROTES--")
    print("1.- Lista")
    print("2.- Busqueda")
    print("3.- Dicionario")
    print("4.- Archivo")
    print("5.- Salir")

    opcion = input("SELECCIONA UNA OPCION: ")

    if opcion == "1":
 
     Productos = input("Ingresa los productos separados por un espacio:")
     n2 = Productos.split()
     print ("Los productos son: ")

     for producto in Productos:
      print (producto)
        

    if opcion == "2":

      Productos = input("Ingresa los nombres de los productos separados por un espacio: ")
      n3= Productos.split()
      buscar = input("Ingresa el nombre del producto que quieres buscar: ")

      if buscar in Productos: 
        print ("Producto encontrado", buscar)
      else:
        print ("Producto no existe")

    if opcion == "3":

         productos = {                                              
             1:{"Producto": "Papas", "Precio": 20, "Marca": "Sabritas" },
             2:{"Producto": "Rufles", "Precio": 24, "Marca": "Sabritas"},
             3:{"Producto": "Cheetos", "Precio": 25, "Marca": "Sabritas"},
            }

         ID = int(input("Ingresa el id: "))
         if ID in productos:
            print ("Datos del producto")
            print ("Producto:", productos[ID]["Producto"])
            print ("Precio:", productos[ID]["Precio"])
            print ("Marca:", productos[ID]["Marca"])

         else:
            print ("No existe")

    if opcion == "4":

        recuperacion = open ("archivo.txt", "r")
        datos = recuperacion.readlines()

        print ("Datos recuperados")

        for dato in datos:
         print (dato.strip())
        recuperacion.close()

    if opcion == "5":
         print("Has salido")
         break

    #fatima martinez santiago
   