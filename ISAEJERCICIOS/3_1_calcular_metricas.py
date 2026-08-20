"""
Ejercicio 3.1 - Calculadora Estadística Multivariable

Idea clave: *numeros junta todos los argumentos posicionales sueltos en
una tupla, y **opciones junta todos los argumentos con nombre en un
diccionario. Es el mismo patrón que usa pandas en métodos como
DataFrame.agg(): recibes N valores y opciones extra para decidir qué
hacer con ellos.
"""


def calcular_metricas(*numeros, **opciones):
    operacion = opciones.get("operacion", "suma")
    redondear = opciones.get("redondear", False)

    if operacion == "promedio":
        resultado = sum(numeros) / len(numeros)
    else:
        resultado = sum(numeros)

    if redondear:
        decimales = redondear if isinstance(redondear, int) and redondear is not True else 2
        resultado = round(resultado, decimales)

    return resultado


if __name__ == "__main__":
    print(calcular_metricas(10, 20, 30, operacion="promedio"))
    print(calcular_metricas(1.234, 5.678, operacion="suma", redondear=1))
