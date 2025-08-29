def analizar_finanzas(**kwargs):
    print(f"Elemenots a analizar: {kwargs}")
    return sum(kwargs.values())

print(f"Resultado del análisis: {analizar_finanzas(sueldo=2000, renta=-800, transporte=-150, comida=-300, freelance=500)}")
