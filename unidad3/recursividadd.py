#RECURSIVIDAD
def cuenta_regresiva (n):
    if n <= 0:
        print("Inicio")
    else: 
        print(n)
        cuenta_regresiva(n-1)

cuenta_regresiva(5)

print("--------------------------------------------------")
#SUMA
def sumar(numeros):
    if len(numeros) == 0:
        return 0
    return numeros[0] + sumar(numeros[1:])

print(sumar([1, 2, 3, 4]))

print("---------------------------------------------------")
#FACTORIAL
def factorial(x):
    if x == 0 or x == 1:
        return 1
    return x * factorial(x-1)

print(factorial(3))

print("-----------------------------------------------------")
#PALIDROMO
def palindromo(texto):
    texto = texto.lower

#PALINDROMO

def palindromo(texto):
    texto = texto.lower()

    if len(texto) <= 1:
        return True
    if texto[0] != texto[-1]:
        return False

    return palindromo(texto[1:-1])

print(palindromo("somos"))

print ("--------------------")


#Invertir palabras

def invertir(texto1):

    if len(texto1) < 1:
        return texto1
    return invertir(texto1[1:]) + texto1

print(invertir("python"))

print ("--------------------------")
#Potencia

def potencia(base,exponente):
    if exponente==0:
        return 1
    return base * potencia(base, exponente -1)
print (potencia(5, 5))

#fatima martinez santiago