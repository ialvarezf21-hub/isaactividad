"""
Ejercicio 6.2 - Aplanador de Listas Multidimensionales (Flatten)

Idea clave: por cada elemento, preguntas "¿esto es una lista o un dato
suelto?". Si es lista, te vuelves a llamar a ti mismo con ESA sublista.
Si es un dato suelto, lo agregas al resultado. Este ejercicio es clásico
en entrevistas técnicas de empresas como Google o Meta, justamente
porque prueba si entiendes bien el caso base vs. el caso recursivo.
"""


def aplanar_lista(lista_anidada):
    resultado = []
    for elemento in lista_anidada:
        if isinstance(elemento, list):
            resultado.extend(aplanar_lista(elemento))
        else:
            resultado.append(elemento)
    return resultado


if __name__ == "__main__":
    datos = [1, [2, [3, 4], 5], 6, [7]]
    print(aplanar_lista(datos))
