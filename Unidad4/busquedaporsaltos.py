#bloqueporbloque 
#dentro de cada bloque va a ir buscando numeros 
#math = operaciones matematicas 
import math
numeros = [int(x) for x in input ("Ingresa los numeros separados por espacio: ").split()]
buscar = int (input("Ingresa el numero a buscar: "))


n = len(numeros)
#salto = salto de bloque  #sqrt bliblioteca de la libreria de math va a definir numeros enteros
salto = int(math.sqrt(n))

inicio = 0
fin = salto 
#al tener el minimo checar 1 por 1 cual es el numero menor 
while inicio < n and numeros[min(fin, n)-1] < buscar:
    inicio = fin 
    fin  += salto 

    if inicio >= n:
        break 

for i in range(inicio, min(fin,n)):
    if numeros[i] == buscar:
        print("Numero encontrado: ", i)
        break 
else:
    print ("Numero no encontrado")

#fatima martinez santiago