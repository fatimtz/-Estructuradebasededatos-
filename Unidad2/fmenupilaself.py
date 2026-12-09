class Pila:
    def  __init__(self):
        self.dato = []


    def push(self):
        numero = int (input("Ingresa un dato numerico: "))
        self.dato.append(numero)
        print("Haz ingresado correctamente")


    def pop(self):
        if len(self.dato) == 0:
            print ("La pila esta vacia")
        else:
           numero = self.dato.pop()
           print ("Numero eliminado: ", numero)


    def mostrar(self):
        print ("La pila es: ", self.dato)


P = Pila ()

while True:
    print("----- MENU DE PILA-----")
    print("1.- Insertar")
    print("2.- Eliminar")
    print("3.- Mostrar")
    print("4.- Salir")


    opcion = input("SELECCIONA UNA OPCION: ")

    
    if opcion == "1":
  
       P.push()

    elif opcion == "2":
        P.pop()

    elif opcion == "3":
        P.mostrar()
 
    elif opcion == "4":
        print ("Has salido")

        break 
    else:
         print("Opcion invalida")

         #fatima martinez santiago