#1.-calificaciones-tema
calificaciones = [85,75,90,80,70,100]
#mostrar
print("Las calificaciones son: ",calificaciones)
#acceda e imprima 3
print("La calificacion numero 3 es: ",calificaciones[2])
#modificar un elemento del arreglo
calificaciones[5] = 99
print("las calificaciones modificadas son: ", calificaciones)
#recorrer arreglo
print("Calificaciones indivuduales: ")
for calificacion in calificaciones:
    print (calificacion)

#2.- Productos
productos = []
for i in range(5):
    producto = input ("Ingresa un producto: ")
    productos.append(producto)
print("Los productos son: ",productos)
print("productos resgistrados en la lista es: ")
for producto in productos:
    print(producto)

#3.-Estudiantes
#arreglo vacio
estudiantes = []
#solicitar 3 estudiantes al usuario
for i in range(3):
    nombre = input ("Ingresa el nombre del estudiante: ")
    estudiantes.append(nombre)
#mostrar arreglo original
print("Los nombres de los estudiantes son ",estudiantes)
#insertar un alumno en la posicion2 
nuevo = input("Ingresa un nuevo estudiante: ")
estudiantes.insert(1,nuevo)
print("Los estudiantes finales son: ",estudiantes)

#4.-peliculas
#definimos un arreglo 5 peliculas
peliculas = ["Cenicienta","Blanca Nieves","IronMan","Moana","Cars"]
print(peliculas)
#pedir una pelicula e insertarlo en la posicion que desee el usuario
nuevo1 = input("Ingresa otra pelicula: ")
posicion = int(input("Ingresa la posicion donde lo quieras guardar: "))
peliculas.insert(posicion,nuevo1)
#imprimir los nuevos resultados
print("Las peliculas son: ",peliculas)
for pelicula in peliculas:
    print(pelicula)

#fatima martinez santiago