def filtrar_rutas_validas(rutas, distancias_max):
    rutas_validas = []
    for i in range(len(rutas)):
        origen, destino, distancia = rutas[i]
        if distancia <= distancias_max[i]:
            rutas_validas.append((origen, destino, distancia))

    return rutas_validas


rutas = [
    ("Madrid", "Barcelona", 620),
    ("Madrid", "Valencia", 350),
    ("Barcelona", "Valencia", 350)
]

distancias_max = [600, 400, 500]

rutas_permitidas = filtrar_rutas_validas(rutas, distancias_max)
print(rutas_permitidas)