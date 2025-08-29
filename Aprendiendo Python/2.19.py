def anotados(golesAnotados):
    total = 0
    for golesAnotados in golesAnotados.values():
        total += golesAnotados[0]
    return total

def recibidos(golesRecibidos):
    total = 0
    for golesRecibidos in golesRecibidos.values():
        total += golesRecibidos[1]
    return total

#Nombre del equipo rival y luego anotados, recibidos
resultados = {
    "Equipo A": (3, 2),
    "Equipo B": (1, 1),
    "Equipo C": (4, 0)
}

print(f"Goles anotados: {anotados(resultados)}")
print(f"Goles recibidos: {recibidos(resultados)}")