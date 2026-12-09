
#metodo de seleccion - selection sort
#busca el numero mas pequeño y lo manda al principio

numeros = [int (x) for x in input ("Ingresa los numeros separados por espacio").split()]

for i in range(len(numeros)):
    menor = i
    for j in range(i +1, len(numeros)):
        if numeros[j] < numeros[menor]:
            menor = j

    aux = numeros[i]
    numeros[i]= numeros[menor]
    numeros[menor] = aux
print ("Lista ordenada: ", numeros)
#fatima martinez santiago