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
# CALCULAR HORAS VISTAS POR CONTENIDO
# ==============================================================

titulos = []
horas_por_titulo = []

for fila in filas:
    titulo = str(obtener_valor(fila, "titulo")).strip()
    horas = obtener_valor(fila, "horas_vistas")

    if horas is None:
        horas = 0

    if titulo != "":
        if titulo in titulos:
            posicion = titulos.index(titulo)
            horas_por_titulo[posicion] += horas
        else:
            titulos.append(titulo)
            horas_por_titulo.append(horas)

# Ordenar de mayor a menor cantidad de horas vistas

for i in range(len(titulos)):
    for j in range(i + 1, len(titulos)):
        if horas_por_titulo[j] > horas_por_titulo[i]:
            aux = horas_por_titulo[i]
            horas_por_titulo[i] = horas_por_titulo[j]
            horas_por_titulo[j] = aux

            aux = titulos[i]
            titulos[i] = titulos[j]
            titulos[j] = aux


# ==============================================================
# PREGUNTA 1
# ==============================================================

pregunta_1 = "¿Cuál es el contenido más popular de Netflix?"

def calcular_respuesta_1():
    if len(titulos) == 0:
        return "No hay datos disponibles."

    return (
        "El contenido más popular es "
        + titulos[0]
        + ", con "
        + "{:,}".format(horas_por_titulo[0])
        + " horas vistas acumuladas."
    )

respuesta_1 = calcular_respuesta_1()

titulo_grafica_1 = "Top 5 contenidos por horas vistas (millones)"
opciones_grafica_1 = titulos[:5]
valores_grafica_1 = []

for i in range(len(opciones_grafica_1)):
    valores_grafica_1.append(
        round(horas_por_titulo[i] / 1000000, 2)
    )

pasos_1 = [
    "Se revisaron todos los registros de Netflix.",
    "Se agruparon los contenidos por título.",
    "Se sumaron sus horas vistas.",
    "Se ordenaron de mayor a menor.",
    "Se identificó el contenido con más horas vistas."
]


# ==============================================================
# PREGUNTA 2
# ==============================================================

pregunta_2 = "¿Qué tiene más presencia en Netflix, películas o series?"

def calcular_respuesta_2():
    peliculas = 0
    series = 0

    for fila in filas:
        tipo = str(obtener_valor(fila, "tipo")).lower()

        if "película" in tipo:
            peliculas += 1
        elif "serie" in tipo:
            series += 1

    if peliculas > series:
        return "Las películas tienen más apariciones en el Top 10."
    elif series > peliculas:
        return "Las series tienen más apariciones en el Top 10."
    else:
        return "Las películas y series tienen la misma cantidad de apariciones."

respuesta_2 = calcular_respuesta_2()

titulo_grafica_2 = "Apariciones de películas y series"
opciones_grafica_2 = ["Películas", "Series"]

def calcular_valores_grafica_2(opciones):
    peliculas = 0
    series = 0

    for fila in filas:
        tipo = str(obtener_valor(fila, "tipo")).lower()

        if "película" in tipo:
            peliculas += 1
        elif "serie" in tipo:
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
    "Se contaron las apariciones de películas y series.",
    "Se compararon las cantidades.",
    "Se identificó cuál tiene más presencia."
]


# ==============================================================
# PREGUNTA 3
# ==============================================================

pregunta_3 = "¿Cuáles son los 5 contenidos más populares de Netflix?"

def calcular_respuesta_3():
    if len(titulos) == 0:
        return "No hay datos disponibles."

    resultado = "Los 5 contenidos más populares por horas vistas son: "

    limite = min(5, len(titulos))

    for i in range(limite):
        resultado += (
            str(i + 1)
            + ". "
            + titulos[i]
            + " ("
            + "{:,}".format(horas_por_titulo[i])
            + " horas)"
        )

        if i < limite - 1:
            resultado += "; "

    return resultado

respuesta_3 = calcular_respuesta_3()

titulo_grafica_3 = "Top 5 contenidos más populares"
opciones_grafica_3 = titulos[:5]
valores_grafica_3 = []

for i in range(len(opciones_grafica_3)):
    valores_grafica_3.append(
        round(horas_por_titulo[i] / 1000000, 2)
    )

pasos_3 = [
    "Se revisaron todos los registros de Netflix.",
    "Se agruparon los registros por título.",
    "Se sumaron las horas vistas de cada contenido.",
    "Se ordenaron los contenidos de mayor a menor.",
    "Se seleccionaron los cinco más populares."
]
