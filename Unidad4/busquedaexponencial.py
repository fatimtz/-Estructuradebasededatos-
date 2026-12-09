
#va a ser diferentes busquedas conforme a condiciones 
numeros = [int(x) for x in input ("Ingresa los numeros separados por espacio: ").split()]
buscar = int (input("Ingresa el numero a buscar: "))

#-1 porque debe revisar una posicion

n = len(numeros) 
indice = -1

if n > 0 and numeros [0] == buscar:
    indice = 0
else: 
    i = 1 
    while i < n and numeros[i] <= buscar:
        i = i * 2  #indice recorriendo 2 x 2
    inicio = i // 2   #busqueda binaria
    fin = min(i, n-1)

    while inicio <= fin:
        medio = (inicio + fin) // 2 #busquedabinaria
        if numeros[medio] == buscar:
            indice = medio 
            break 
        elif numeros [medio] < buscar:
            inicio = medio + 1
        else: 
            fin = medio - 1

print ("Indice encontrado: ", indice) 

if indice != -1:  #! diferente 
    print ("Numero encontrado en el indice: ", indice)
else:
    print ("Numero no encontrado")

    #fatima martinez santiago