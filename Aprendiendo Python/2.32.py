def simulación(*ventas):
    total_ingresos = 0
    for producto, cantidad, precio in ventas:
        total_ingresos += cantidad * precio
    return total_ingresos

# Ejemplo de uso
total = simulación(
    ("Producto A", 10, 15.0),
    ("Producto B", 5, 25.0),
    ("Producto C", 3, 50.0)
)
print(f"Ingresos totales: {total}")