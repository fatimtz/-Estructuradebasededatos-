#modificaciones
numeros = []
for i in range(7):
    num = int(input ("Agrega un numero: "))
    numeros.append(num)
print(numeros)

posicion1 = int(input("Ingresa la posicion que deseas modificar: "))
nuevon = int(input("Ingresa el nuevo numero: "))


numeros[posicion1] =nuevon #unica forma por pociciones
print("Arreglo modificado: ", numeros)

print("/////////////////////////////////")

palabras = []
for i in range(8):
    pala = input ("Agrega una palabra: ")
    palabras.append(pala)
print(palabras)

posicion2 = int(input("Ingresa la posicion que deseas modificar: "))
nuevop= input("Ingresa la nueva palabra: ")

palabras[posicion2] = nuevop
print(palabras)


print("/////////////////////////////////")

juntar = []
for i in range(9):
    junta = input ("Agrega un dato (palabra, numero o simbolo) de tu preferencia: ")
    juntar.append(junta)
print(juntar)

posicion3 = int(input("Ingresa la posicion que deseas modificar: "))
nuevoj = input("Ingresa el nuevo dato: ")
juntar[posicion3]= nuevoj
print("El arreglo modificado es: ", juntar)

print("/////////////////////////////////")

frutas = []
for i in range(5):
    fruta = input ("Agrega una fruta: ")
    frutas.append(fruta)
print(frutas)

posicion = int(input("Ingresa la posicion que deseas modificar: "))
nuevo = input("Ingresa el nuevo valor: ")

frutas[posicion]= nuevo
print("Arreglo modificado: ", frutas)

#fatima martinez santiago