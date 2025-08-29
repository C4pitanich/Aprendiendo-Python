def calcular_ranking(estudiantes):
    promedios = []
    for id_estudiante, materias in estudiantes.items():
        total = 0
        cantidad = 0
        for calificaciones in materias.values():
            total += sum(calificaciones)
            cantidad += len(calificaciones)
        promedio = total / cantidad
        promedios.append((id_estudiante, promedio))

    # Ordenamos de mayor a menor promedio
    ranking = sorted(promedios, key=lambda x: x[1], reverse=True)
    return ranking

estudiantes = {
    101: {"matemáticas": [85, 90, 78], "ciencias": [88, 85, 80]},
    102: {"matemáticas": [92, 88, 84], "ciencias": [75, 80, 85]},
    103: {"matemáticas": [78, 85, 88], "ciencias": [90, 95, 92]}
}

ranking = calcular_ranking(estudiantes)
print("Ranking de estudiantes por promedio:")
for id_estudiante, promedio in ranking:
    print(f"Estudiante {id_estudiante}: promedio {promedio:.2f}")