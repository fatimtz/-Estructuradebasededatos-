#recorrer
materias = []
for i in range(5):
    asignatura = input("ingresa la materia: ")
    materias.append(asignatura)
print(materias)

print("recorrido")
for asignatura in materias:
    print(asignatura)

print("/////////////////////////////")

#recorrido por longitud
programacion = []
for i in range(5):
    lenguaje = input("ingresa un lenguaje de programacion: ")
    programacion.append(lenguaje)
print(programacion)
for i in range(len(programacion)):
    print("la posicion es: ",i)
    print("el lemguaje es: ",programacion[i])

    #fatima martinez santiago