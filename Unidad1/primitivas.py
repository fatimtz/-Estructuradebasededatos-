edad = int(input("Ingresa tu edad: "))

nombre = ["Pedro, Luis, Maria, Anna, Juan"]

nombre.insert(2,edad) #para agregar informacion y elegir posicion
print(nombre)

datos = []
datos.append(input("ingresa tu nombre: "))
datos.append(int(input("ingresa tu edad: ")))
datos.append(input("ingresa tu localidad: ")) 
datos.append(int(input("ingresa tu numero de telefono: ")))
datos.append(input("ingresa tu hobby: "))
datos.append(input("ingresa tu carrera: "))
datos.append(input("ingresa tu cancion favorita: "))
datos.append(input("ingresa tu pelicula fovorita: "))
datos.append(input("ingresa tu color favorito: "))
datos.append(input("ingresa el nombre de tu mascota: "))

print("MIS DATOS PERSONALES SON:")
print(datos)
datos.insert(5,input("ingresa tu promedio: "))
print(datos)


#fatima martinez santiago