#Crear una cola

cola = []

capacidad = int(input("Ingresa la capacidad: "))
for i in range (capacidad):
    nombre = input ("Ingresa un nombre: ")
    cola.append(nombre)
print (cola)


#Desencolar
#att = cola.pop(0)
#print (att)
#print (cola)

#ver quién es el siguiente en salir 

if len(cola)>0:
    siguiente = cola[0] 
    cola.pop(0)
    print ("El siguiente es: ", siguiente)
print (cola)



#print ("Personas restantes en mi cola: ", len(cola))

#print ("----------------------------------------")

#cola1 = ["Luis", "Pedro", "Miguel"]
 
#while cola1: 
  #  eliminar = cola1.pop(0)
    #print ("El eliminado es: ", eliminar)
#print ("La cola esta vacia")


