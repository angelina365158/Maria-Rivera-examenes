"""reporte de calificaiones"""

matematicas = 17
ciencia = 14
historia = 15

"""pesos de cada curso"""
peso_matematicas = 0.4
peso_ciencia = 0.3
peso_historia = 0.3

"""nota final ponderada"""
nota_final = (matematicas*peso_matematicas) + (ciencia*peso_ciencia) + (historia*peso_historia)

"""mensaje de la nota final"""
print(f"la nota final es: {nota_final:.1f}")

"""mensaje de aprobado o no"""
aprobado = nota_final >= 13
print(f"¿Aprobado?: {aprobado}")

"""cadena resumen"""

if nota_final == aprobado:
    estado = "Aprobado"
if nota_final != aprobado:
    estado = "Desaprobado"
print(f"El estudiante obtuvo una nota final de {nota_final:.1f} y su estado final es: {aprobado}")

