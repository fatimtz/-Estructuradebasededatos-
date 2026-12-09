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


# Crear el árbol
raiz = Nodo1(10)
raiz.izquierda = Nodo1(5)
raiz.derecha = Nodo1(6)
raiz.izquierda.izquierda = Nodo1(8)
raiz.izquierda.derecha = Nodo1(9)

print("\n El preorden es: ")
preorden(raiz)
print("\n El inorden es: ")
inorden(raiz)
print("\n El postorden es: ")
postorden(raiz)

#fatima martinez santiago