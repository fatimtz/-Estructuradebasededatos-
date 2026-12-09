
class ColaDinamica:

    def __init__(self):
        self.cola = []

    def enqueue(self, elemento):
        self.cola.append(elemento)
        print("Cliente agregado correctamente:", elemento)

    def dequeue(self):
       if len(self.cola) == 0:
        print("La cola está vacía")
       else:
        eliminar = self.cola.pop(0)
        print("Cliente atendido:", eliminar)


    def front(self):
        if len(self.cola) == 0:
            print("La cola está vacía")
        else:
            print("El proximo turno es:", self.cola[0])

    def rear(self):
        if len(self.cola) == 0:
            print("No hay clientes esperando")
        else:
            print("El ultimo turno es:", self.cola[-1])


    def isempty(self):
          return len(self.cola) == 0

    def mostrar(self):
           print(self.cola)

cola = ColaDinamica()


while True:
             print("-- MENU PRINCIPAL --")
             print("1.- Registrar nuevo cliente")
             print("2.- Consultar proximo turno")
             print("3.- Consultar ultimo en la cola")
             print("4.- Atender siguiente cliente")
             print("5.- Verificar si hay clientes esperando")
             print("6.- Mostrar todos los turnos pendientes")
             print("7.- Salir")

             opcion = input("SELECCIONA UNA OPCION: ")



             if  opcion == "1":
        
               nombre = input("Ingresar nombre del cliente: ")
               cola.enqueue(nombre)

             elif opcion == "2":
                  cola.front()

             elif opcion == "3":
                    cola.rear()

             elif opcion == "4":
                  cola.dequeue()

             elif opcion == "5":
                if cola.isempty():
                    print("No hay clientes esperando")
                else:
                    print("Hay clientes esperando")

             elif  opcion == "6":
                  cola.mostrar()
                  
             elif opcion == "7":
                  print("Has salido")
                  break
                 
             else:
                  print ("Datos incorrectos")

#fatima martinez santiago