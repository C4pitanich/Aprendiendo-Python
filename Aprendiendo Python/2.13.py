def promedio101(estudiantes):
    print(estudiantes)
    print("Calificaciones:")
    print(estudiantes["calificaciones"])
    notas = estudiantes["calificaciones"]
    promedio = sum(notas.values()) / len(notas)
    print(f"Promedio de calificaciones de {estudiantes["nombre"]}: {promedio}")

estudiantes = {
    101: {"nombre": "Ana", "edad": 16, "calificaciones": {"matemáticas": 85, "ciencias": 90}},
    102: {"nombre": "Luis", "edad": 17, "calificaciones": {"matemáticas": 78, "ciencias": 88}}
}
print("\nAlumno/a:")
promedio101(estudiantes[101])
print("\nAlumno/a:")
promedio101(estudiantes[102])
