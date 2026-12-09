#metodo de mezcla - mergesort
#ocupa ordenamiento de menor a mayor con recursividad
#separa izquierda derecha (mayores, menores
#// es para dividir  a la mitad

def merge_sort(lista):
    if len(lista) > 1:
        mitad = len(lista) // 2
        izquierda = lista[:mitad]
        derecha = lista [mitad:]
        merge_sort(izquierda)
        merge_sort(derecha)



        i = j = k = 0
        while i < len(izquierda) and j < len (derecha):
            if izquierda[i] < derecha[j]:
                lista[k] = izquierda[i]
                i += 1
            else:
                lista[k] = derecha[j]
                j += 1
                k += 1
        while i < len(izquierda):
            lista[k] = izquierda[i]
            i += 1
            k += 1

        while j < len(derecha):
            lista[k] = derecha[j]
            j += 1
            k += 1

n = input("Ingresa los numeros separados por espacio: ")
numeros = [int (x) for x in n.split()]
print ("La lista ordenada es: ", numeros)

#fatima martinez santiago