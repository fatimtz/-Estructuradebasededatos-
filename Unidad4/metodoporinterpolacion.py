
#Busqueda donde esté 
#condiciones dentro del ciclo parte por parte hasta encontrar el numero declarado

numeros2 = [int(x) for x in input ("Ingresa los numeros separados por espacio: ").split()]
buscar2 = int (input("Ingresa el numero a buscar: "))

inicio2 = 0
fin2= len(numeros2) - 1

while inicio2 <= fin2 and buscar2  >= numeros2[inicio2] and buscar2 <= numeros2[fin2]:
    pos = inicio2 +((buscar2 - numeros2[inicio2]) * 
    (fin2 - inicio2) // (numeros2[fin2]-numeros2[inicio2]))

    if numeros2[pos] == buscar2:
        print ("Numero encontrado en la posicion: ", pos)
        break 

    elif numeros2[pos] < buscar2:
        inicio = pos + 1

    else: 
        fin2 = pos - 1
else: 

    print ("Numero no encontrado")
    #fatima martinez santiago