capacidad = 3
cola =[]

numeros = (input("Ingresa valores con espacio: "))
separacion = numeros.split()

print ("---Enqueue---")  #enqueue = agregar

for numero in  separacion:
    if len(cola) == capacidad:
        print ("IS FULL ¡ERROR! No puedes agregar", numero)

    else: 
        cola.append(numero)
        print ("Añadido", numero)

#front consulta el primer elemento #rear consulta el ultimo elemento

print ("---CONSULTAR REAR Y FRONT--")

if len(cola) == 0:
    print ("Is empty! La cola está vacia")
else: 
    print ("El primer elemento es: ", cola[0])
    print ("El ultimo elemento es: ", cola[-1])




#agregar
#consultar el primero 
#consultar el ultimo 
#eliminar 

#Dequeue

print ("---DEQUEUE---")

if len(cola)==0:
    print ("Isempty la pila esta vacia")
else: 
    eliminado = cola.pop(0)
    print ("Dequeue eliminado: ", eliminado)
print (cola)

#fatima martinez santiago