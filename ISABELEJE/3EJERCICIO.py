registro_ventas = [
    ("electronica", 2500),
    ("ropa", 400),
    ("juguetes", 100),
    ("hogar", 800),
    ("ropa", 300),
    ("electronica", 1500),
    ("hogar", 500),
    ("juguetes", 110),
    ("hogar", 40)
]

ventas_totales = {}
for categoria, monto in registro_ventas:
    categorias = categoria.strip()
    ventas_totales[categorias] = ventas_totales.get(categorias, 0) + monto

print("Ventas por categoría:")
for cat, total in ventas_totales.items():
    print(f" -  {cat}: ${total:.2f}")

mas_vendido = max(ventas_totales.items(), key=lambda x: x[1])

print(f"\nCategoría más vendida: {mas_vendido[0]} con un total de ${mas_vendido[1]:.2f }")

