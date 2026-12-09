#Metodo Binaria
#ordena numeros los divide y los busca parte por parte 
numeros1 = [int(x) for x in input ("Ingresa los numeros separados por espacio: ").split()]

buscar1 = int(input("Ingresa el numero a buscar: "))
inicio = 0
fin = len(numeros1) - 1
encontrado1 = False 

while inicio <= fin:
    medio = (inicio + fin) // 2

    if numeros1[medio] == buscar1:
        print ("Numero encontrado en la posicion: ", medio)
        encontrado1 = True
        break 

    elif buscar1 < numeros1[medio]:
        fin = medio -1

    else: 
        inicio = medio + 1

if encontrado1 == False:
    print ("Numero no encontrado")

#fatima martinez santiago