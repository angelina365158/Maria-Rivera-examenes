"""Crear un decorador conteo"""

from datetime import datetime

def conteo(funcion):
    #Decorador que cuenta la cantidad de parámetros y valida que sea mayor que 1 antes de ejecutar
    def wrapper(*args, **kwargs):
        #Contar total de parámetros (args excluyendo self + kwargs)
        cantidad = len(args) + len(kwargs)
        print(f"Cantidad de parámetros usados: {cantidad}")

        if cantidad <= 1:
            print("Debe usar más de un parámetro para procesar la función")
            return

        #Ejecutar función original
        resultado = funcion(*args, **kwargs)
        print("La función fue ejecutada exitosamente")
        return resultado

    return wrapper


@conteo
def registrar_alumno(nombre, edad, hora=None, minuto=None, *notas):
    #Registra un alumno con su edad, hora de registro y calcula la media
    #Si no se pasan hora y minuto, se toma la hora actual del sistema
    ahora = datetime.now()
    hora = hora if hora is not None else ahora.hour
    minuto = minuto if minuto is not None else ahora.minute

    #Calcular la media de las notas
    if notas:
        media = sum(notas) / len(notas)
    else:
        media = 0

    print(f"{nombre} de {edad} años ha sido registrado a las " 
          f"{hora} horas con {minuto} minutos.")
    print(f"Promedio de notas: {media:.2f}")
    return media


#PRUEBA
if __name__ == "__main__":
    print("\n- Caso válido -")
    registrar_alumno("Pedro", 30, 16, 20, 15, 18, 14, 17)

    print("\n- Caso con pocos parámetros (inválido) -")
    registrar_alumno("Sofía")