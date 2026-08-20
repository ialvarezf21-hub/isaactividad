"""
Ejercicio 3.2 - Sistema de Logging Flexible con Contexto

Idea clave: nivel es fijo y obligatorio, *etiquetas deja poner cero o
mil tags sueltos, y **metadatos deja poner cualquier dato extra sin
tener que definir de antemano cuáles van a existir. Así arman sus logs
empresas como Datadog o Sentry.
"""


def auditar_evento(nivel, *etiquetas, **metadatos):
    linea = f"[{nivel.upper()}]"

    if etiquetas:
        tags = ", ".join(f"#{etiqueta}" for etiqueta in etiquetas)
        linea += f" Tags: {tags}"

    if metadatos:
        pares = ", ".join(f"{clave}: {valor}" for clave, valor in metadatos.items())
        linea += f" | Metadatos -> {pares}"

    print(linea)


if __name__ == "__main__":
    auditar_evento("error", "seguridad", "auth", usuario="admin", ip="192.168.1.50", intento=3)
    auditar_evento("info")
