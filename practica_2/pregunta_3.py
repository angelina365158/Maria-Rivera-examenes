"""1. Reciba un string que representa un precio en soles (ejemplo: "123.50","45","20.99")
2. Intente convertirlo a un número decimal (float)
3. Tenga las siguientes excepciones:
   - Si el texto está vacío, debe lanzar un ValueError("El precio no
   puede estar vacío").
   - Si el texto contiene caracteres inválidos (ejemplo: "abc", "12a3"),
   debe lanzar un ValueError("Formato de precio inválido").
   - Si el número es negativo, debe lanzar un ValueError("El precio no
puede ser negativo")."""

def convertir_precio(texto: str) -> float:
    #Caso de string vacío
    if texto.strip() == "":
        raise ValueError("El precio no puede estar vacío")

    #Caracteres invalidos
    try:
        valor = float(texto)
    except ValueError:
        raise ValueError("Formato de precio inválido")

    # Caso de número negativo
    if valor < 0:
        raise ValueError("El precio no puede ser negativo")
    return valor

"""- El programa debe pedir tres precios al usuario, usar la función
convertir_precio y almacenarlos en una lista.
- Finalmente, mostrar:
o La lista con los precios convertidos.
o El precio promedio de los tres valores ingresados"""

#Programa principal
precios = []

for i in range(1, 4):
    entrada = input(f"Ingrese precio {i}: ")
    try:
        precio = convertir_precio(entrada)
        precios.append(precio)
    except ValueError as e:
        print("Error:", e)
print("\nPrecios válidos ingresados:", precios)

if precios:
    promedio = sum(precios) / len(precios)
    print(f"Promedio: {promedio:.2f}")
else:
    print("No se ingresaron precios válidos.")