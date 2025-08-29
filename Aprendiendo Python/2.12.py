inventario = [("laptop", 1200, 5), ("mouse", 25, 50), ("teclado", 100, 30)]
print(inventario)
print(type(inventario))

mas_caro = max(inventario, key=lambda item: item[1])
print(mas_caro)