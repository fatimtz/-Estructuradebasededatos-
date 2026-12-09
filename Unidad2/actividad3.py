class ColaEstatica:
    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.micola = [None] * capacidad
        self.frente = 0
        self.final = 0
        self.tamano = 0

    def enqueque(self, elemento):
        if self.tamano == self.capacidad:
            print("La cola está llena")
            return False

        self.micola[self.final] = elemento
        self.final = (self.final + 1) % self.capacidad
        self.tamano += 1
        print("Se ha agregado correctamente:", elemento)
        return True

    def dequeue(self):
        if self.tamano == 0:
            print("La cola está vacía, no puedes eliminar")
            return None

        elemento = self.micola[self.frente]
        self.micola[self.frente] = None
        self.frente = (self.frente + 1) % self.capacidad
        self.tamano -= 1

        print("Se ha eliminado correctamente:", elemento)
        return elemento


    def front(self):
         if len(self.micola)== 0:
                print ("La cola esta vacia")
         else: 
                print ("El elemento enfrente es: ", self.micola[0])


    def rear(self):
          if len(self.micola)== 0:
               print ("La cola esta vacia")
          else: 
               print ("El elemento final es: ", self.micola[-1])

             
    def mostrar(self):
        if self.tamano == 0:
            print("La cola está vacía")
            return

        elementos = []
        indice = self.frente

        for _ in range(self.tamano):
            elementos.append(self.micola[indice])
            indice = (indice + 1) % self.capacidad

        print("La cola ordenada es:", elementos)


class ColaDinamica:

    def __init__(self):
        self.cola = []

    def enqueue(self, elemento):
        self.cola.append(elemento)
        print("Se ha agregado correctamente:", elemento)

    def dequeue(self):
        if len(self.cola) == 0:
            print("La cola está vacía")
        else:
            eliminar = self.cola.pop(0)
            print("Se ha eliminado correctamente:", eliminar)


    def front(self):
        if len(self.cola) == 0:
            print("La cola está vacía")
        else:
            print("El elemento del frente es:", self.cola[0])

    def rear(self):
        if len(self.cola) == 0:
            print("La cola está vacía")
        else:
            print("El elemento final es:", self.cola[-1])


    def mostrar(self):
           print(self.cola)


cola = ColaDinamica()
while True:
    print("-- MENU PRINCIPAL --")
    print("1.- Cola Estatica")
    print("2.- Cola Dinamica")
    print("3.- Salir")

    opcion = input("SELECCIONA UNA OPCION: ")

    if opcion == "1":

        capacidad = int(input("Ingresa la capacidad: "))
        micola = ColaEstatica(capacidad)

        dato = input("Ingresa datos separados por espacio: ")
        elementos = dato.split()

        for elemento in elementos:
            micola.enqueque(elemento)

        while True:
            print("--- Cola Estatica ---")
            print("1.- Agregar")
            print("2.- Front")
            print("3.- Rear")
            print("4.- Eliminar")
            print("5.- Mostrar")
            print("6.- Salir")

            opcion = input("SELECCIONA UNA OPCION: ")

            if opcion == "1":
                dato = input("Ingresa datos separados por espacio: ")
                elementos = dato.split()

                for elemento in elementos:
                    micola.enqueque(elemento)

            elif opcion == "2":
                micola.front()

            elif opcion == "3":
                micola.rear()

            elif opcion == "4":
                micola.dequeue()

            elif opcion == "5":
                micola.mostrar()

            elif opcion == "6":
                print("Has salido")
                break

            else:
                print("Datos incorrectos")

   
    elif opcion == "2":

        while True:
            print("-- Cola Dinamica --")
            print("1.- Agregar")
            print("2.- Front")
            print("3.- Rear")
            print("4.- Eliminar")
            print("5.- Mostrar")
            print("6.- Salir")

            opcion = input("SELECCIONA UNA OPCION: ")

            if opcion == "1":

                elemento = input("Ingresa datos separados por espacio: ")
                elementos = elemento.split()

                for dato in elementos:
                    cola.enqueue(dato)

            elif opcion == "2":
                cola.front()

            elif opcion == "3":
                cola.rear()

            elif opcion == "4":
                cola.dequeue()

            elif opcion == "5":
                cola.mostrar()

            elif opcion == "6":
                print("Has salido")
                break

            else:
                print("Datos incorrectos")

    elif opcion == "3":
        print("Has salido del programa")
        break

    else:
        print("Datos incorrectos")

        #fatima martinez santiago