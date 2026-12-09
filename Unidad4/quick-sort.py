#ordenamiento pibote
#pibote ( numero que se va el primer numero o el ultimo)
def quicksort(lista, inicio,fin):
    if inicio < fin:
        pivote = lista[fin]
        i= inicio -1
        
        for j in range(inicio, fin):
            if lista[j] <= pivote:   #declara mediante un pivote cual es el inicio y cual el final
                i += 1
                lista[i],lista[j]=lista[j],lista[i]
        
        lista[i +1],lista[fin]=lista[fin],lista[i +1]     #funcion que ordena
        p = i + 1
        
        quicksort(lista, inicio, p -1)
        quicksort(lista, p +1, fin)


n = input("Ingresa los numeros separados por espacio: ")
numeros = [int (x) for x in n.split()]
quicksort(numeros, 0, len(numeros) -1)
print ("Lista ordenada: ", numeros)

#fatima martinez santiago