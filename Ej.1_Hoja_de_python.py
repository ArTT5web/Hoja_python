#EJERCICIO 1-PYTHON REGISTRO DE CALIFICACIONES
def pedir_calificacion(numero):
    calificacion=float(input(f"Calificacion {numero}: "))
    while calificacion < 0 or calificacion > 10:
        print("Error: debe ser de 0 a 10")
        calificacion = float(input("Captura de nuevo: "))
    return calificacion
print("===REGISTRO DE CALIFICACIONES===")
cantidad = int(input("¿Cuantos alumnos vas a registrar?: "))
if cantidad <= 0:
    print("Cantidad no válida")
else:
    alumnos = []

    for i in range(cantidad):
        nombre = input("Nombre del alumno: ")
        c1 = pedir_calificacion(1)
        c2 = pedir_calificacion(2)
        c3 = pedir_calificacion(3)
        promedio = (c1 + c2 + c3) / 3
        if promedio >= 6:
            estado = "Aprobado"
        else:
            estado = "Reprobado"
        alumnos.append({"nombre": nombre, "promedio": promedio, "estado": estado})
    print("===REPORTE FINAL===")
    for alumno in alumnos:
        print(alumno["nombre"], alumno["promedio"], alumno["estado"])
