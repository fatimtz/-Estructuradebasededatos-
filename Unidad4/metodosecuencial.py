#Metodo secuencial lineal
#declarar una variable hasta que se cumple una funcion, debe tener ciclo for y condicion
numeros = [int(x) for x in input ("Ingresa los numeros separados por espacio: ").split()]

buscar = int(input("Ingresa el numero a buscar: "))
encontrado = False 

for i in range(len(numeros)):
    if numeros[i] == buscar:
        print ("Numero encontrado en la posicion: ", i)  #i hace el recorrido 
        encontrado = True 
        break 

if encontrado == False:
    print ("Numero no encontrado")



#fatima martinez santiago