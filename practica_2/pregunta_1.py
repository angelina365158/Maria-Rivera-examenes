"""- Crear una función llamada procesar_notas(estudiantes) la cual va a recibir
un diccionario donde las claves serán los nombres de los estudiantes y sus
valores serán listas con 3 notas.
- Calcular el promedio de cada estudiante.
- Devolver un nuevo diccionario donde la clave sea el nombre del estudiante
y el valor sea otro diccionario con:
promedio: que será el promedio de notas
estado: “aprobado” si es mayor o igual a 11, “desaprobado” si es menor
- Mostrar en pantalla el estudiante con mayor promedio"""

#Funcion
def procesar_notas(entudiantes):
    resultados = {}
    mayor_promedio = 0
    mejor_estudiante = ""

    for nombre, notas in estudiantes.items():
        promedio = sum(notas) / len(notas)
        estado = "aprobado" if promedio >= 11 else "desaprobado"
        #Crear diccionario interno para cada estudinate
        resultados[nombre] = {"promedio": promedio,"estado": estado}

        if promedio > mayor_promedio:
            mayor_promedio = promedio
            mejor_estudiante = nombre

    # Mostrar al estudiante con mayor promedio
    print(f"El estudiante con mayor promedio es {mejor_estudiante} con {mayor_promedio:.2f}")
    return resultados

# Ejemplo de uso
estudiantes = {"Jeff": [18, 20, 16],"Dayana": [9, 10, 8],"Francis": [18, 17, 19],"Juan": [11, 12, 10]}

resultado = procesar_notas(estudiantes)

print("\nResultados finales:")
for alumno, datos in resultado.items():
    print(f"{alumno}: Promedio = {datos['promedio']:.2f}, Estado = {datos['estado']}")