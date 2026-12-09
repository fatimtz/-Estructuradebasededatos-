#RECURSIVIDAD
def cuenta_regresiva (n):
    if n <= 0:
        print("Inicio")
    else: 
        print(n)
        cuenta_regresiva(n-1)

#SUMA
def sumar(numeros):
    if len(numeros) == 0:
        return 0
    return numeros[0] + sumar(numeros[1:])


#FACTORIAL
def factorial(x):
    if x == 0 or x == 1:
        return 1
    return x * factorial(x-1)


#PALINDROMO

def palindromo(texto):
    texto = texto.lower()

    if len(texto) <= 1:
        return True
    if texto[0] != texto[-1]:
        return False

    return palindromo(texto[1:-1])

#INVERTIR

def invertir(texto1):
    if len(texto1) <=1:
        return texto1
    return invertir(texto1[1:]) + texto1[0]



#POTENCIA

def potencia(base, exponente):
    if exponente == 0:
        return 1
    return base * potencia(base, exponente - 1)

#suma de numeros 

def suma_numeros(n):
    if n <=0:
        return 0
    return n + suma_numeros(n-1)

#sumar lista
def sumar_lista(lista):
    if not lista:
        return 0
    return lista[0] + sumar_lista (lista[1:])

#mcd
def mcd(a, b):
    if b==0:
        return a
    return mcd(b, a % b) 


#suma de digitos
def sumar_digitos(num):
    if num==0:
        return 0
    return (num % 10) + sumar_digitos(num//10)

#convertir decimal a binario 

def decimal_binario(dec):
    if dec < 2:
        return str(dec)  #str conversion a string 
    return decimal_binario(dec // 2) + str(dec % 2)

class Nodo:
 def __init__(self, valor, izq=None, der=None):
  self.valor, self.izq, self.der =valor, izq, der


def recorrer_inorden(nodo):
    if nodo is None:
        return 
    recorrer_inorden(nodo.izq)
    print (nodo.valor, end=" ")
    recorrer_inorden(nodo.der)

def sumar_entradas():
  dato = input("Ingresa un numero o (escribe fin para terminar): ")
  if dato.lower() == "fin":
       return 0
  return int (dato) + sumar_entradas()


def pedir_clave(intentos= 3):
    if intentos== 0:
        print ("Cuenta bloqueada")
        return False 
    clave = input(f"Ingresa la contraseña ({intentos}) intentos: ")
    if clave == "1234":
        print ("Acceso otorgado")
        return True 
    return pedir_clave(intentos -1)


def eliminar_vocales(texto):
    if not texto:
        return ""
    if texto[0].lower() in "aeiou":
        return eliminar_vocales(texto[1:])
    return texto[0] + eliminar_vocales(texto[1:])


while True:
             print("-- MENU PRINCIPAL --")
             print("1.- Cuenta regresiva")
             print("2.- Sumar")
             print("3.- Factorial")
             print("4.- Palindromo")
             print("5.- Invertir")
             print("6.- Potencia")
             print("7.- Suma de numeros")
             print("8.- Suma de lista")
             print("9.- MCD")
             print("10.- Suma de digitos")
             print("11.- Decimal a binario")
             print("12.- Recorrido Inorden")
             print("13. Pedir numeros hasta que el usuario diga fin")
             print("14. Pedir clave")
             print("15. Eliminar vocales ")
             print("16.- Salir")

             opcion = input("SELECCIONA UNA OPCION: ")

             if  opcion == "1":
                  Numero = int(input("Ingresar el numero: "))
                  cuenta_regresiva(Numero)
             
             elif opcion == "2":

                  Suma = []
                  numeros = input("Ingresa los numeros que quieres sumar separados por un espacio: ")

                  for numero in numeros.split():
                    Suma.append(int(numero))
                  print("El resultado de la suma es:", sumar(Suma))

             elif opcion == "3":
                    Factor = int(input("Ingresa el numero: "))
                    print("El factorial es:", factorial(Factor))
                    

             elif opcion == "4":
                   Palabra= input("Ingresa la palabra: ")
                   print ("El palindromo es: ",  palindromo(Palabra))

             elif opcion == "5":
                Invertirp= input("Ingresa la palabra a invertir: ")
                print ("La palabra invertida es: ", invertir(Invertirp))

             elif  opcion == "6":
                  Base = int(input("Ingresa la base: "))
                  Exponente = int(input("Ingresa el exponente: "))
                  print("La potencia es:", potencia(Base, Exponente))
                  
             elif opcion == "7":
                 x = int(input("Ingresa un numero: "))
                 print (suma_numeros(x))

             elif opcion == "8":

               p= (input("Ingresa numeros separados por un espacio: "))
               b= [int(x) for x in p.split()]
               print (sumar_lista(b))


             elif opcion == "9":
                   a= int (input("Ingresa el numero a: "))
                   b= int  (input("Ingresa el numero b: "))      
                   print (mcd(a, b))

             elif opcion == "10":
               s= int(input("Ingresa un numero: "))
               print (sumar_digitos(s))

             elif opcion == "11":

                deci=int (input("Ingresa el numero que deseas convertir: "))
                print (decimal_binario(deci))


             elif opcion == "12":
              izq1= int(input("Ingresa el lado izquierdo: "))
              raiz= int (input("Ingresa la raiz: "))
              der1=int (input("Ingresa el lado derecho: "))
              arbol= Nodo(raiz, Nodo(izq1), Nodo(der1))
              recorrer_inorden(arbol)

             elif opcion == "13":
              
              print ("Total acumulado: ", sumar_entradas())

             elif opcion == "14":
                 pedir_clave()

             elif opcion == "15":
                fg= input("Ingresa una palabra o un parrafo: ")
                print (eliminar_vocales(fg))

             elif opcion == "16":
                  print("Has salido")
                  break
                 
             else:
                  print ("Datos incorrectos")

#fatima martinez santiago