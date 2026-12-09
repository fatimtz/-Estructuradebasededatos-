#self sirve para que los metodos puedan acceder a los datos y funciones 


class Pila:
    def __init__(self):
        self.elementos = []


    def  push(self, dato):
        self.elementos.append(dato)


    def mostrar(self):
       print (self.elementos)
 


pl = Pila()

pl.push(10)
pl.push(10)


pl.mostrar()

#fatima martinez santiago
