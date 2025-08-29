def simular_mercado(precios_diarios, operaciones):
    total = 0
    acciones_en_mano = []

    for tipo, dia in operaciones:
        precio = precios_diarios[dia]

        if tipo == "compra":
            acciones_en_mano.append(precio)  # Guardamos el precio de compra

        elif tipo == "venta":
            if acciones_en_mano:
                precio_compra = acciones_en_mano.pop(0)  # Vendemos la más antigua (FIFO)
                ganancia = precio - precio_compra
                total += ganancia
            else:
                print(f"⚠️ No hay acciones para vender el día {dia} (se ignora la operación)")

    return total

precios_diarios = [100, 105, 102, 110, 108]
operaciones = [("compra", 0), ("venta", 3), ("compra", 2), ("venta", 4)]

resultado = simular_mercado(precios_diarios, operaciones)
print(f"Ganancia/pérdida total: {resultado}")