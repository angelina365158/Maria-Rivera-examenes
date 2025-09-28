"""- Crear una función normalizar_nombres(nombres)
- El parámetro recibe una lista de string de nombres (6 como mínimo)
- Este quitará el espacio antes y después si lo hubiera
- Convierte en tipo título
- Si hubiera más nombre los debe separar (si debe haber el caso en el input de
datos)
- Devuelve también eliminando duplicados manteniendo el orden de la primera
- No mutará la lista original"""

#Funcion
def normalizar_nombres(nombres):
    lista_normalizada = []
    vistos = set()

    for item in nombres:
        #Quitar espacios al inicio y final
        item = item.strip()
        #Separar si hay varios nombres en un mismo string
        partes = item.split()
        for nombre in partes:
            #Convertir en título
            nombre_titulo = nombre.title()
            #Agregar solo si no es duplicado
            if nombre_titulo not in vistos:
                lista_normalizada.append(nombre_titulo)
                vistos.add(nombre_titulo)
    return lista_normalizada

# Ejemplo de uso
nombres = ["  luz clarita  ","MARCOS","luz ","dayanara","maria angelina","  juan pablo "]

resultado = normalizar_nombres(nombres)

print("Lista original:", nombres)
print("Lista normalizada:", resultado)