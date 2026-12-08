nombre=[]
def nombre1():

 nombres = int(input("Ingresa cuantos estudiantes deseas agregar: "))
 for i in range(nombres):
   alumnos = input("Ingresa el nombre: ")
   nombre.append(alumnos)

edad=[]
def edades():
 cantidad = int(input("Ingresa cuantas edades deseas agregar: "))
 for i in range(cantidad):
    ed = int(input("Ingresa la edad: "))
    edad.append(ed)

carrera=[]
def carreras():
  cantidad1 = int(input("Ingresa cuantas carreras deseas agregar: "))
  for i in range(cantidad1):
    ing = input("Ingresa la carrera: ")
    carrera.append(ing)




while True:
 print("Que deseas agreagar")
 print("1.-Nombre   ")
 print("2.- Edad")
 print("3.-Carrera")

 opcion = input("SELECCIONA UNA OPCION: ")

              
 if opcion == "1":
   nombre1()
   print(nombre)
   while True:
     print("Quieres agregar mas  ")    
     print("1.-Si  ")
     print("2.- No")
   
     opcion = input("SELECCIONA UNA OPCION: ")
   
     if opcion == "1":
        nombre1()
        print(nombre)
        break
     elif opcion == "2":
        print(nombre)
        break
     else:
         print("VALOR INCORRECTO")
   
 elif opcion == "2":
     edades()
     print(edad)
     while True:
       print("Quieres agregar mas  ")    
       print("1.-Si  ")
       print("2.- No")
   
       opcion = input("SELECCIONA UNA OPCION: ")
   
       if opcion == "1":
         edades()
         print(edad)
         break
       elif opcion == "2":
         print(edad)
         break
     else:
         print("VALOR INCORRECTO")
    
 
 elif opcion == "3":
     carreras()
     print(carrera)
     while True:
       print("Quieres agregar mas  ")    
       print("1.-Si  ")
       print("2.- No")
   
       opcion = input("SELECCIONA UNA OPCION: ")
   
       if opcion == "1":
         carreras()
         print(carrera)
         break
       elif opcion == "2":
         print(carrera)
         break
     else:
         print("VALOR INCORRECTO")
   
 

else:
     print("VALOR INCORRECTO")                
                                     