def ordenar(lista):
    return sorted(lista, key=lambda x: x[1], reverse=True)

puntuaciones = [("Ana", 85), ("Luis", 90), ("María", 78)]
print(f"Orden de mayor a menor  de puntuaciones: {ordenar(puntuaciones)}")