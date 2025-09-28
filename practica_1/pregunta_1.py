"""Usando tipos de datos y sus conversiones"""

nombre = "Angelina"
salario = 1000
edad = "28"
empresa = "DENIS"

print("Tipo de variable de 'nombre':", type(nombre))
print("Tipo de variable de 'salario':", type(salario))
print("Tipo de variable de 'edad':", type(edad))
print("Tipo de variable de 'conpañia':", type(empresa))

"""conversion de edad"""
edad_int = int(edad)

"""determinar el potencial del bono"""
if edad_int > 30:
    print("Usted tiene un bono del 10% en el mes de diciembre")
if edad_int <= 30:
    print("Usted tiene un bono del 5% en el mes de diciembre")

"""el bono final"""
bono_1 = salario**2 + (salario*0.1)
bono_2 = salario**2 + (salario*0.05)

if edad_int > 30:
    bono_1 = (salario**2) + (salario*0.1)
    print("El total es:" , bono_1)
if edad_int <= 30:
    bono_2 = (salario**2) + (salario*0.05)
    print("El total es:" , bono_2)