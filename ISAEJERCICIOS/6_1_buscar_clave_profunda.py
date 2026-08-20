"""
Ejercicio 6.1 - Navegación de JSON / Diccionarios Profundamente Anidados

Idea clave de la recursión: 1) un caso base que detiene la función
(encontraste la clave, o ya no hay más dónde buscar), y 2) un caso
recursivo que la función se llama a sí misma con un pedazo más pequeño
del problema. Este es el mismo problema que resuelven los SDKs de AWS o
MongoDB al buscar una clave dentro de un JSON de configuración con
profundidad desconocida.
"""


def buscar_clave_profunda(estructura, clave_objetivo):
    if not isinstance(estructura, dict):
        return None

    if clave_objetivo in estructura:
        return estructura[clave_objetivo]

    for valor in estructura.values():
        if isinstance(valor, dict):
            encontrado = buscar_clave_profunda(valor, clave_objetivo)
            if encontrado is not None:
                return encontrado

    return None


if __name__ == "__main__":
    config = {
        "app": {
            "database": {
                "credenciales": {"password": "abc123"}
            }
        }
    }

    print(buscar_clave_profunda(config, "password"))
    print(buscar_clave_profunda(config, "no_existe"))
