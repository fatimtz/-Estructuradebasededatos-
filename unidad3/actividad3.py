class Nodo1:
    def __init__(self, dato1):
        self.dato = dato1
        self.izquierda = None
        self.derecha = None


def preorden(nodo):
    if nodo:
        print(nodo.dato, end=" ")
        preorden(nodo.izquierda)
        preorden(nodo.derecha)


def inorden(nodo):
    if nodo:
        inorden(nodo.izquierda)
        print(nodo.dato, end=" ")
        inorden(nodo.derecha)


def postorden(nodo):
    if nodo:
        postorden(nodo.izquierda)
        postorden(nodo.derecha)
        print(nodo.dato, end=" ")


a = int(input("Ingresa la raiz: "))
b = int(input("Ingresa el segundo nodo: "))
c = int(input("Ingresa el tercer nodo: "))
d = int(input("Ingresa el cuarto nodo: "))
e = int(input("Ingresa el quinto nodo: "))
f = int(input("Ingresa el sexto nodo: "))
g = int(input("Ingresa el septimo nodo: "))
h = int(input("Ingresa el octavo nodo: "))
i = int(input("Ingresa el noveno nodo: "))
j = int(input("Ingresa el decimo nodo: "))
        

raiz = Nodo1(a)
raiz.izquierda = Nodo1(b)
raiz.derecha = Nodo1(c)
raiz.izquierda.derecha = Nodo1(d)
raiz.izquierda.izquierda(e)
raiz.derecha.izquierda= Nodo1(f)
raiz.derecha.izquierda.izquierda = Nodo1(g)
raiz.derecha.izquierda.derecha = Nodo1(h)
raiz.derecha.izquierda.derecha.izquierda= Nodo1(h)
raiz.derecha.derecha= Nodo1(i)

while True:
             print("-- MENU PRINCIPAL --")
             print("1.- Preorden")
             print("2.- Inorden")
             print("3.- Postorden")
             print("4.- Salir")

             opcion = input("SELECCIONA UNA OPCION: ")

             if opcion == "1":
                print("\n El preorden es: ")
                preorden(raiz)

            
             elif opcion == "2": 
                print("\n El postorden es: ")  
                inorden(raiz)


             elif opcion == "3":
                print("\n El postorden es: ")
                postorden(raiz)

             elif opcion == "4":
               print("Has salido")
               break
                                 
             else:
                 print ("Datos incorrectos")

 #fatima martinez santiago