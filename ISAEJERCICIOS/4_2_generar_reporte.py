"""
Ejercicio 4.2 - Fusión y Desempaquetado Combinado de Listas y Tuplas

Idea clave: puedes usar * varias veces y ** en la misma llamada, sobre
estructuras distintas (una tupla y una lista), sin unirlas antes en una
variable intermedia. Los SDKs de Slack usan algo parecido para combinar
bloques de mensaje fijos con metadata dinámica en una sola llamada.
"""


def generar_reporte(titulo, *secciones, **firmas):
    print(f"--- {titulo} ---")
    for seccion in secciones:
        print(f"* {seccion}")
    for cargo, nombre in firmas.items():
        print(f"Firmado por {cargo}: {nombre}")


secciones_base = ("Resumen ejecutivo", "Resultados")
secciones_extra = ["Riesgos", "Próximos pasos"]
firmantes = {"gerente": "Ana Ruiz", "auditor": "Pedro León"}

if __name__ == "__main__":
    generar_reporte("Reporte Q3", *secciones_base, *secciones_extra, **firmantes)
