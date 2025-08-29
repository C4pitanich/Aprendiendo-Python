def calcular_promedio(*args):
    notaprom = sum(args)/len(args)
    return notaprom

print(f"El cálculo del promedio es: {calcular_promedio(85, 90, 78, 92)}")