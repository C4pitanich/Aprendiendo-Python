def ventasHoy(ventas):
    venHoy = len(ventas)
    return venHoy

def promVentas(ventas):
    print(f"Total de las ventas de hoy: {sum(ventas)}")
    prom = (sum(ventas))/len(ventas)
    return prom

ventas_diarias = [200, 450, 300, 400, 350, 500, 600]
print(f"Ventas hechas hoy: {ventasHoy(ventas_diarias)}")
print(f"El promedio de las ventas de hoy: {promVentas(ventas_diarias)}")