def calc_precio_total(paquetes):
    resultado = {}
    for destino, precio_por_dia, dias in paquetes:
        precio_total = precio_por_dia * dias
        resultado[destino] = precio_total
    return resultado

paquetes = [
    ("Paris", 200, 5),
    ("Roma", 150, 4),
    ("Londres", 180, 3)
]

precios = calc_precio_total(paquetes)
print(precios)

