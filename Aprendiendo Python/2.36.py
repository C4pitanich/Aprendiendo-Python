def actualizar_inventario(inventario, tienda, **kwargs):
    if tienda not in inventario:
        inventario[tienda] = {}

    for producto, cambio in kwargs.items():
        if producto in inventario[tienda]:
            inventario[tienda][producto] += cambio
        else:
            inventario[tienda][producto] = cambio

    return inventario

inventario = {
    "Tienda A": {"producto_1": 50, "producto_2": 30},
    "Tienda B": {"producto_1": 20, "producto_2": 40}
}


estado = actualizar_inventario(inventario, tienda="Tienda A", producto_1=10, producto_2=-5)
print(estado)