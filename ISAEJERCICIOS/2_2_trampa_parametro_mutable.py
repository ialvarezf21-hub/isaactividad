"""
Ejercicio 2.2 - Refactorización de la Trampa del Parámetro Mutable

Idea clave: Python evalúa el valor por defecto de un parámetro UNA sola
vez, en el momento en que se define la función (no en cada llamada). Si
ese valor por defecto es mutable (una lista, un diccionario), todas las
llamadas terminan compartiendo el MISMO objeto. Es un bug tan común que
le ha pasado hasta a devs senior en empresas grandes. El arreglo
estándar en la industria es usar None como valor por defecto y crear el
objeto nuevo dentro de la función.
"""


# --- versión con bug (NO usar en producción) ---
def agregar_bitacora_bug(mensaje, historial=[]):
    historial.append(mensaje)
    return historial


# --- versión corregida, patrón idiomático con None ---
def agregar_bitacora(mensaje, historial=None):
    if historial is None:
        historial = []
    historial.append(mensaje)
    return historial


if __name__ == "__main__":
    print("Con bug (arrastra estado entre llamadas):")
    print(agregar_bitacora_bug("login"))
    print(agregar_bitacora_bug("logout"))  # <- aquí aparece el bug

    print("\nCorregido (cada llamada empieza limpia):")
    print(agregar_bitacora("login"))
    print(agregar_bitacora("logout"))
