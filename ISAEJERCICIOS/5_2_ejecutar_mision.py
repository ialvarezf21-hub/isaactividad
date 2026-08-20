"""
Ejercicio 5.2 - Gestor de Tareas Asíncronas Simulado con Hooks

Idea clave: al_exito y al_error son "ganchos" (hooks): funciones que tú
mismo defines afuera y le pasas a ejecutar_mision para que las llame
según lo que pase. JavaScript popularizó este patrón con las promesas
(.then / .catch), pero en Python se usa igual en librerías como Celery.
"""

import random


def ejecutar_mision(nombre_tarea, al_exito=None, al_error=None):
    exito = random.choice([True, False])

    if exito:
        resultado = f"'{nombre_tarea}' completada sin problemas"
        if al_exito:
            al_exito(nombre_tarea, resultado)
    else:
        mensaje_error = f"'{nombre_tarea}' falló por timeout"
        if al_error:
            al_error(nombre_tarea, mensaje_error)


def cuando_exito(tarea, resultado):
    print(f"OK  -> {resultado}")


def cuando_falla(tarea, error):
    print(f"ERROR -> {error}")


if __name__ == "__main__":
    random.seed(1)  # fija el resultado solo para que la demo sea repetible
    ejecutar_mision("Backup nocturno", al_exito=cuando_exito, al_error=cuando_falla)
