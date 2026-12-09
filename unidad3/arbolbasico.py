
class Nodo:
    def _init_(self,dato):
        self.dato = dato
        self.izquierda = None
        self.derecha = None
#crear los nodos
raiz = Nodo(10)
raiz.izquierda = Nodo(3)
raiz.derecha = Nodo(20)

print("Raiz: ",raiz.dato)
print("Izquierda: ",raiz.izquierda.dato)
print("Derecha: ",raiz.derecha.dato)


#Arbol basico 

class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.izquierda = None
        self.izquierda = None

        #self permite mandar llamar a la clase 
        #init para declarar los valores

#crear los nodos
raiz = Nodo(10)
raiz.izquierda = Nodo(3)
raiz.derecha = Nodo(20)

print ("Raiz: ", raiz.dato)
print ("Izquierda: ", raiz.izquierda.dato)
print ("Derecha: ", raiz.derecha.dato)

# Recorrido de un árbol
# Preorden:  raíz - izquierda - derecha
# Inorden:   izquierda - raíz - derecha
# Postorden: izquierda - derecha - raíz
#end es como si fuera la raiz

#fatima martinez santiago