
#ordena 1 por 1 sin tener que ir al indice siempre el menor al principio
#metodo de inserccion

#def inserccion():
numeros = []
for i in range(1, len(numeros)):  #1 determina que lo inserta de manera directa
    actual = numeros[i]
    j= i -1
    while j >=0 and numeros[j] > actual:
        numeros [j + 1]= numeros[j]
        j-=1 # para que el valor j sepa que el - sea el numero menor

    numeros[j+1]= actual


n = input("Ingresa los numeros separados por espacio: ")
numeros = [int (x) for x in n.split()]
print ("Lista ordenada: ", numeros)
#fatima martinez santiago