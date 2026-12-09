class colaDinamica:

    def __init__(self):
        self.cola=[]


def enqueue(self, elemento):
    self.cola.append(elemento)
    print  ("Se ha agregado correctamente", elemento)


def dequeue (self):
    if len(self.cola)== 0:
        print ("La cola esta vacia")
    else: 
         eliminar = self.cola.pop(0)
    print ("Se ha eliminado correctamente: ", eliminar)


def front(self):
    if len(self.cola)== 0:
        print ("La cola esta vacia")
    else: 
        print ("El elemento enfrente es: ", self.cola[0])

def rear(self):
     if len(self.cola)== 0:
        print ("La cola esta vacia")
     else: 
        print ("El elemento final es: ", self.cola[-1])


def mostrar(self):
    print(self.cola)


mi_cola = colaDinamica()

xy = input("Ingresa un valor separado por espacio: ")
yx = xy.split()


for yx in yx:
    mi_cola.enqueue(yx)

mi_cola.mostrar()
mi_cola.dequeue()
mi_cola.mostrar()

#fatima martinez santiago