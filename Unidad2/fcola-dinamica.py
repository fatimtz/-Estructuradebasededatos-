cola = []
print ("La cola inicial es: ", cola)

#enquee agregar

cola.apppend("A")
print ("Se agregó correctamente")
cola.append("B")
print ("Se agrego correctamente")
cola.append("C")
print ("Se agrego correctamente")
cola.append("D")
print ("Se agrego correctamente")
cola.append("E")
print ("Se agrego correctamente")

eliminar = cola.pop(0)
print ("Se elimino correctamente ", eliminar)
print (cola)
eliminar1=cola.pop(0)
print ("Se elimino correctamente ", eliminar)
print (cola)


if len(cola)== 0:
    print ("La pila esta vacia")
else:
    print ("Tiene elementos")

   # para que los metodos puedan acceder, permite que cada objeto guarde y modifique sus propios datos (atributos) sin mezclarse 
   
   

