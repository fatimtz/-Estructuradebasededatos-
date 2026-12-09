mi_pila= []


  #siestállena
def isempty(mi_pila):
     return len (mi_pila)==0

#parainsertar
def push( mi_pila, elemento):
   mi_pila.append(elemento)  #insertar
   print ("Apilado", elemento)

#paraeliminar
def pop(mi_pila):
    if isempty(mi_pila):
        print  ("La pila está vacia, no se puede eliminar")
        return None 
    return mi_pila.pop


#para ver la cima
def peek(mi_pila):
    if isempty(mi_pila):
        return "Esta vacia no hay datos"
    return mi_pila[-1]


def tamaño(mi_pila):
    return len(mi_pila)


#para agregar datos

push(mi_pila, 5)
push(mi_pila, 9)
push(mi_pila, 4)


#para ver si esta vacia
print ("La pila esta vacia? ", isempty(mi_pila))
     
#tamaño

print ("El tamaño de la pila es: ", tamaño(mi_pila))


#cima

print ("La cima es: " peek(mi_pila))


#despilado

print ("Despilado: ", (mi_pila))

#mostrar

print ("La pila es: ", (mi_pila))

#fatima martinez santiago

