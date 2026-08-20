# 1. Entrada de datos
nombre_cliente = input("Ingrese el nombre del cliente: ")
precio_base = float(input("Ingrese el precio base del producto: $"))
cantidad = int(input("Ingrese la cantidad adquirida: "))
es_vip = input("¿Tiene membresía VIP? (si/no): ").lower() == "si"


# 2. Calcular el total sin descuento
total_sin_descuento = precio_base * cantidad


# 3. Aplicar las reglas de descuento
if cantidad >= 5 and es_vip:
    descuento_porcentaje = 25
elif cantidad >= 5 or es_vip:
    descuento_porcentaje = 15
else:
    descuento_porcentaje = 0


# 4. Calcular el descuento y el total final
monto_descuento = total_sin_descuento * (descuento_porcentaje / 100)
total_final = total_sin_descuento - monto_descuento


# 5. Imprimir resumen formal del cobro
print("\n==========================================")
print("           RESUMEN DE COBRO")
print("==========================================")
print(f"Cliente:              {nombre_cliente}")
print(f"Precio unitario:      ${precio_base:.2f}")
print(f"Cantidad adquirida:   {cantidad}")
print(f"Membresía VIP:        {'Sí' if es_vip else 'No'}")
print("------------------------------------------")
print(f"Subtotal:             ${total_sin_descuento:.2f}")
print(f"Descuento aplicado:   {descuento_porcentaje}%")
print(f"Monto descontado:     ${monto_descuento:.2f}")
print(f"TOTAL A PAGAR:        ${total_final:.2f}")
print("==========================================")
print("        ¡Gracias por su compra!")
print("==========================================")                                                                                                                                                                                                    