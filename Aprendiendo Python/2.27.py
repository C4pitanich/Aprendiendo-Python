from operator import index


def ventasAnálisis(ventas):
    print("**Análisis estadístico de las ventas**")
    total = sum(ventas)
    prom = (total)/len(ventas)
    maxMes = ventas.index(max(ventas))
    mesMasVentas = maxMes + 1
    return {"Mes con mas ventas" : mesMasVentas, "Promedio" : prom, "Total" : total}



ventas_mensuales = [2000, 2500, 3000, 2800, 3500, 4000, 4200, 3800, 3600, 3900, 4100, 4500]

ventas = ventasAnálisis(ventas_mensuales)
print(f"Resultado del análisis: {ventas}")