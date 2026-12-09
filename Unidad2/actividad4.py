#pilaestatica
pila = []


def isEmpty():
    return len(pila) == 0

def isFull():
    return len(pila) == capacidad_maxima

def push(elemento):
    if isFull():
        print("No se pueden agregar elementos")
    else:
        pila.append(elemento)
        print("Se agrego correctamente el elemento")

def pop():
    if isEmpty():
        print("No se puede eliminar nada")
        return None
    else:
        elementoE = pila.pop()
        print("Se a eliminado correctamente ", elementoE)
        return elementoE

def peek():
    if isEmpty():
        print("La pila esta vacia, no hay elemento en la cima: ")
        return None
    else:
        return pila[-1]


#piladinamica

mi_pila = []

#siestállena
def isempty(mi_pila):
    return len(mi_pila) == 0

#parainsertar
def pushDinamica(mi_pila, elemento):
    mi_pila.append(elemento)
    print("Apilado", elemento)

#paraeliminar
def popDinamica(mi_pila):
    if isempty(mi_pila):
        print("La pila está vacia, no se puede eliminar")
        return None
    return mi_pila.pop()

#para ver la cima
def peekDinamica(mi_pila):
    if isempty(mi_pila):
        return "Esta vacia no hay datos"
    return mi_pila[-1]


def tamaño(mi_pila):
    return len(mi_pila)


#colas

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
        if self.tamano == 0:
            print("La cola está vacía")
        else:
            print("El elemento del frente es:", self.micola[self.frente])

    def rear(self):
        if self.tamano == 0:
            print("La cola está vacía")
        else:
            print("El elemento final es:", self.micola[(self.final - 1) % self.capacidad])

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
    print("1.- Pila")
    print("2.- Cola")
    print("3.- Salir")

    opcion = input("SELECCIONA UNA OPCIÓN: ")

    if opcion == "1":

        while True:
            print("-- MENU PRINCIPAL DE PILAS --")
            print("1.- Pila Estatica")
            print("2.- Pila Dinamica")
            print("3.- Salir")

            opcion = input("SELECCIONA UNA OPCION: ")

            if opcion == "1":

                capacidad_maxima = int(input("Ingresa la capacidad: "))
                
                while True:
                    print("- MENU PRINCIPAL DE PILAS ESTATICAS -")
                    print("1.- Empty/vacia")
                    print("2.- Full/Llena")
                    print("3.- Push/Insertar")
                    print("4.- Pop/Eliminar")
                    print("5.- Peek/Que elemento está en la cima")
                    print("6.- Mostrar pila")
                    print("7.- Salir")

                    opcion = input("SELECCIONA UNA OPCION: ")

                    if opcion == "1":
                        print("¿La pila esta vacia? ", isEmpty())

                    elif opcion == "2":
                        print("¿La pila esta llena? ", isFull())

                    elif opcion == "3":
                        elemento = input("Ingresa los datos: ")
                        push(elemento)

                    elif opcion == "4":
                        pop()

                    elif opcion == "5":
                        print("La cima es: ", peek())

                    elif opcion == "6":
                        print("La pila es: ", pila)

                    elif opcion == "7":
                        print("Haz salido")
                        break

                    else:
                        print("Datos incorrectos")

            elif opcion == "2":

                while True:
                    print("--- MENU PRINCIPAL DE PILAS DINAMICAS ---")
                    print("1.- Empty/Vacía")
                    print("2.- Push/Insertar")
                    print("3.- Pop/Eliminar")
                    print("4.- Peek/Qué elemento está en la cima")
                    print("5.- Tamaño")
                    print("6.- Mostrar pila")
                    print("7.- Salir")

                    opcion = input("SELECCIONA UNA OPCIÓN: ")

                    if opcion == "1":
                        print("¿La pila está vacía?", isempty(mi_pila))

                    elif opcion == "2":
                        elemento = input("Ingresa los datos: ")
                        pushDinamica(mi_pila, elemento)

                    elif opcion == "3":
                        eliminado = popDinamica(mi_pila)
                        if eliminado is not None:
                            print("Elemento eliminado:", eliminado)

                    elif opcion == "4":
                        print("La cima es:", peekDinamica(mi_pila))

                    elif opcion == "5":
                        print("Tamaño de la pila:", tamaño(mi_pila))

                    elif opcion == "6":
                        print("La pila es:", mi_pila)

                    elif opcion == "7":
                        print("Has salido")
                        break

                    else:
                        print("Datos incorrectos")

            elif opcion == "3":
                break

            else:
                print("Datos incorrectos")

    elif opcion == "2":

        while True:
            print("-- MENU PRINCIPAL DE COLAS--")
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
                    print("-- Menu de Cola Estatica --")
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
                    print("-- Menu de  Cola Dinamica --")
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
                break

            else:
                print("Datos incorrectos")

    elif opcion == "3":
        print("Has salido del programa")
        break

    else:
        print("Datos incorrectos")

        #fatima martinez santiago