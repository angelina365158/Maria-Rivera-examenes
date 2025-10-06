"""Crear un programa usando decoradores para mostrar solo la hora
y el minuto del momento que se usa el decorador"""

import datetime
from functools import wraps


def decorador_tiempo(func):
    #Decorador que muestra la hora actual

    @wraps(func)
    def wrapper(*args, **kwargs):
        #Obtener hora actual con segundos
        ahora = datetime.datetime.now()
        hora = ahora.hour
        minuto = ahora.minute
        segundo = ahora.second

        #Mensaje
        print(f"El decorador está siendo ejecutado a las {hora} con {minuto} minutos y {segundo} segundos")

        #Ejecutar función original
        resultado = func(*args, **kwargs)

        #Sumar todos los elementos (args y kwargs)
        elementos = list(args) + list(kwargs.values())
        suma_total = sum(elementos)

        print(f"Suma total de todos los elementos: {suma_total}")
        print(f"Resultado de la función: {resultado}")
        print("-" * 50)

        return resultado

    return wrapper
