#recuperaciondedatos de un dicionario

alumnos = {                                              
   1:{"Nombre": "Fatima", "Edad": 25, "Carrera": "Ing. tics" },
   2:{"Nombre": "Susana", "Edad": 25, "Carrera": "Ing.tics"},
   3:{"Nombre": "Maria", "Edad": 25, "Carrera": "ing. tics"},
                
 }

matricula = int(input("Ingresa la matricula: "))
if matricula in alumnos:
        print ("Datos del estudiante")
        print ("Nombre:", alumnos[matricula]["Nombre"])
        print ("Edad:", alumnos[matricula]["Edad"])
        print ("carrera:", alumnos[matricula]["Carrera"])

else:
 print ("No existe")




#fatima martinez santiago


