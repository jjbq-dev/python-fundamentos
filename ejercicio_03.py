precio_producto = float(input("Ingrese el precio del producto: "))
descuento = float(input("Ingrese el porcentaje de descuento (sin el símbolo %): "))
precio_final = precio_producto - (precio_producto * (descuento / 100))
print(f"El precio final del producto después de aplicar un descuento del {descuento}% es: {precio_final:.2f}")
