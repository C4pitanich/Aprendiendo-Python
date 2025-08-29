def calcProm(notas_estudiantes):
    promedios = {}
    for nombre, calificaciones in notas_estudiantes:
        prom = (sum(calificaciones))/len(calificaciones)
        promedios[nombre] = prom
    return promedios


notas_estudiantes = [ ("Ana", [85, 90, 78]), ("Luis", [88, 92, 80]), ("María", [75, 85, 70]) ]
promedios = calcProm(notas_estudiantes)
print(f"Dicionario de alumnos con sus promedios:\n {promedios}")