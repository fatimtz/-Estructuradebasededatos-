capacidad = 4
cola = []

def enqueue(elemento):
    global cola 
    if len(cola)== capacidad:
        print ("Isfull !Error! No puedes agregar", elemento)
    else: 
        cola.append(elemento)
        print ("Añadido ", elemento)

def dequeue():
    global cola
    if len(cola)== 0:
          print ("Is empty! Esta vacia, no puedes eliminar")
    else:
        eliminado = cola.pop(0)
        print ("El eliminado es: ", eliminado)  


def mostrar_extremos():
    if len (cola) == 0:
      print ("Isempty! La cola esta vacia")
    else:
        print ("El primer elemento es: ", cola[0])
        print ("El ultimo elemento es: ", cola[-1])


dato = input ("Ingresa un dato separado por espacio: ")
elementos_dato = dato.split()
for elemento in elementos_dato:
    enqueue(elemento)
print (cola)

mostrar_extremos()
dequeue()
print (cola)

#agregar
#extremos
#eliminar
#mostrar

#fatima martinez santiago