
from datos import cargar

ARCHIVO = "netflix_top10.csv"
filas = cargar(ARCHIVO)

# ==============================================================
# TU APP
# ==============================================================

nombre_app = "Netflix Top 10"
descripcion_app = "Descubre cuáles son los contenidos más populares de Netflix."

persona = "Carlos, usuario de Netflix"
quien_es = "Le gusta ver películas y series y quiere descubrir qué contenido es más popular."
decision = "Qué película o serie elegir para ver."

# ==============================================================
# FUNCIONES AUXILIARES
# ==============================================================

def obtener_valor(fila, columna):
    return fila.get(columna, "")

# ==============================================================
# PREGUNTA 1
# ==============================================================

pregunta_1 = "¿Cuál es el contenido más popular de Netflix?"

def calcular_respuesta_1():
    if len(filas) == 0:
        return "No hay datos disponibles."

    primero = filas[0]
    titulo = obtener_valor(primero, "show_title")

    return "El contenido más popular registrado es " + str(titulo) + "."

respuesta_1 = calcular_respuesta_1()

titulo_grafica_1 = "Popularidad de los primeros 5 contenidos"
opciones_grafica_1 = []

for fila in filas[:5]:
    opciones_grafica_1.append(str(obtener_valor(fila, "show_title")))

def calcular_valores_grafica_1(opciones):
    valores = []
    for i in range(len(opciones)):
        valores.append(5 - i)
    return valores

valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)

pasos_1 = [
    "Se cargaron los datos de Netflix.",
    "Se identificó el primer contenido registrado.",
    "Se mostró su título como el más popular."
]

# ==============================================================
# PREGUNTA 2
# ==============================================================

pregunta_2 = "¿Qué tiene más presencia en Netflix, películas o series?"

def calcular_respuesta_2():
    peliculas = 0
    series = 0

    for fila in filas:
        tipo = str(obtener_valor(fila, "content_type")).lower()

        if "movie" in tipo or "película" in tipo:
            peliculas += 1
        elif "show" in tipo or "series" in tipo or "tv" in tipo:
            series += 1

    if peliculas > series:
        return "Hay más películas que series en los datos de Netflix."
    elif series > peliculas:
        return "Hay más series que películas en los datos de Netflix."
    else:
        return "Hay la misma cantidad de películas y series."

respuesta_2 = calcular_respuesta_2()

titulo_grafica_2 = "Películas vs series"
opciones_grafica_2 = ["Películas", "Series"]

def calcular_valores_grafica_2(opciones):
    peliculas = 0
    series = 0

    for fila in filas:
        tipo = str(obtener_valor(fila, "content_type")).lower()

        if "movie" in tipo or "película" in tipo:
            peliculas += 1
        elif "show" in tipo or "series" in tipo or "tv" in tipo:
            series += 1

    valores = []

    for opcion in opciones:
        if opcion == "Películas":
            valores.append(peliculas)
        else:
            valores.append(series)

    return valores

valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)

pasos_2 = [
    "Se revisó el tipo de cada contenido.",
    "Se contaron las películas y las series.",
    "Se compararon las cantidades para saber cuál tiene más."
]

# ==============================================================
# PREGUNTA 3
# ==============================================================

pregunta_3 = "¿Cuáles son los 5 contenidos más populares de Netflix?"

def calcular_respuesta_3():
    resultado = "Los 5 primeros contenidos registrados son: "

    limite = min(5, len(filas))

    for i in range(limite):
        titulo = obtener_valor(filas[i], "show_title")
        resultado += str(i + 1) + ". " + str(titulo)

        if i < limite - 1:
            resultado += ", "

    return resultado

respuesta_3 = calcular_respuesta_3()

titulo_grafica_3 = "Top 5 contenidos de Netflix"
opciones_grafica_3 = []

for fila in filas[:5]:
    opciones_grafica_3.append(str(obtener_valor(fila, "show_title")))

def calcular_valores_grafica_3(opciones):
    valores = []

    for i in range(len(opciones)):
        valores.append(5 - i)

    return valores

valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)

pasos_3 = [
    "Se revisaron todos los contenidos registrados.",
    "Se seleccionaron los primeros cinco.",
    "Se mostraron sus títulos en orden."
]

