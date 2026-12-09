

#metodo burbuja - bubble sort 
#compara numeros y coloca siempre los numeros menores al inicio 

#for i = indice 

numeros = []
 #numeros = [int (x) for x in input ("Ingresa los numeros separados por espacio").split()]

for i in range (len(numeros)):                          
        for j in range (len(numeros) -1):              
              if numeros [j] > numeros[j + 1]:
                aux = numeros [j]                                       
                numeros [j]= numeros [j+1]
                numeros [j+1] =aux


n = input("Ingresa los numeros separados por espacio: ")
numeros = [int (x) for x in n.split()]
print ("Lista ordenada: ", numeros)
#fatima martinez santiago