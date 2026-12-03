
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 4: Sistema de Evaluación de Videoteca Digital

# Matriz con la información de las películas
# [Título, Año de lanzamiento, Calificación, Género]

videoteca = [
    ["Pelicula A", 2022, 9.0, "Accion"],
    ["Pelicula B", 2019, 8.5, "Drama"],
    ["Pelicula C", 2021, 8.2, "Ciencia ficcion"],
    ["Pelicula D", 2023, 7.5, "Comedia"],
    ["Pelicula E", 2020, 8.8, "Animacion"],
    ["Pelicula F", 2018, 9.2, "Accion"],
    ["Pelicula G", 2024, 8.0, "Drama"],
    ["Pelicula H", 2021, 7.9, "Suspenso"],
    ["Pelicula I", 2025, 9.5, "Ciencia ficcion"],
    ["Pelicula J", 2017, 6.5, "Comedia"]
]

# Criterios establecidos
calificacion_minima = 8.0
anio_limite = 2020

# Funcion para contar las peliculas que cumplen los criterios
def contar_peliculas(matriz, calificacion, anio):
    contador = 0

    for pelicula in matriz:
        if pelicula[2] >= calificacion and pelicula[1] >= anio:
            contador += 1

    return contador

# Calcular el resultado
total = contar_peliculas(
    videoteca,
    calificacion_minima,
    anio_limite
)

# Mostrar el resultado
print("==========================================")
print(" SISTEMA DE EVALUACION DE VIDEOTECA DIGITAL")
print("==========================================")
print("Calificacion minima:", calificacion_minima)
print("Anio limite:", anio_limite)
print("------------------------------------------")
print("Total de peliculas que cumplen los criterios:", total)
print("==========================================")
