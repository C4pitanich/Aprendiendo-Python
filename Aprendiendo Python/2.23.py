def actualizar(inventario, ventas):
    inventarioActualizado = []
    for i in range(len(inventario)):
        total = inventario[i] - ventas[i]
        inventarioActualizado.append(total)
    return inventarioActualizado

inventario = [50, 30, 20, 10]
ventas = [5, 10, 5, 2]
print(f"Inventario: {inventario}")
print(f"Ventas: {ventas}")
print(f"Inventario actualizado: {actualizar(inventario, ventas)}")