"""
Ejercicio 1.2 - Procesador de Transacciones Financieras (Paso por Asignación)

Idea clave: en Python no existe "paso por valor" ni "paso por referencia"
tal cual como en C. Existe "paso por asignación de objetos". Si el objeto
es mutable (una lista), modificarlo por dentro SÍ se nota afuera. Si es
inmutable (un float), reasignarlo por dentro NO se nota afuera. Este es
el mismo comportamiento que usa el carrito de compras de Amazon: la
lista de precios se actualiza in-place, pero una variable suelta como
la tasa de IVA no.
"""


def aplicar_impuesto(tasa_iva, lista_precios):
    print(f"Antes  -> tasa_iva: {tasa_iva}, lista_precios: {lista_precios}")

    for i in range(len(lista_precios)):
        lista_precios[i] = round(lista_precios[i] * (1 + tasa_iva), 2)

    tasa_iva = 0.0  # esto NO afecta a la variable original fuera de la función

    print(f"Después -> tasa_iva: {tasa_iva}, lista_precios: {lista_precios}")


if __name__ == "__main__":
    iva = 0.19
    precios = [1000, 2500, 4300]

    aplicar_impuesto(iva, precios)

    print(f"Fuera de la función -> iva: {iva}, precios: {precios}")
