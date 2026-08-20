"""
Ejercicio 5.1 - Pipeline de Procesamiento y Filtrado de Datos

Idea clave: en vez de que la función sepa CÓMO filtrar y CÓMO
transformar, tú le pasas esas reglas como funciones (callbacks). Así es
literalmente como funcionan por dentro filter() y map() en Python, y el
mismo principio detrás de los pipelines de datos que procesan streams de
reproducciones en Spotify.
"""


def procesar_coleccion(lista_datos, funcion_transformacion, funcion_filtro):
    resultado = []
    for dato in lista_datos:
        if funcion_filtro(dato):
            resultado.append(funcion_transformacion(dato))
    return resultado


if __name__ == "__main__":
    numeros = [1, 2, 3, 4, 5, 6, 7, 8]

    es_par = lambda n: n % 2 == 0
    duplicar = lambda n: n * 2

    print(procesar_coleccion(numeros, duplicar, es_par))
