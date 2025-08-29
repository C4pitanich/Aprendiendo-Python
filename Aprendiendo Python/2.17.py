def analizar_empleados(empleados):
    while True:
        print("**Ver empleados**")
        print("1. El que más gana")
        print("2. El que menos gana")
        print("3. Los que ganan más de cierta cantidad")
        print("4. Los que ganan menos de cierta cantidad")
        print("5. Salir")

        try:
            opcion = int(input("Elija una opción (1 a 5): "))
            if opcion == 1:
                empleadoMax = max(empleados.items(), key=lambda x: x[1][2])
                print(f"Empleado que más gana: ID {empleadoMax[0]} - {empleadoMax[1]}")
            elif opcion == 2:
                empleadoMin = min(empleados.items(), key=lambda x: x[1][2])
                print(f"Empleado que menos gana: ID {empleadoMin[0]} - {empleadoMin[1]}")
            elif opcion == 3:
                cantidad = float(input("Ingrese la cantidad mínima de salario: "))
                filtrados = {
                    k: v for k, v in empleados.items() if v[2] > cantidad
                }
                print("Empleados que ganan más de", cantidad, ":")
                for id_emp, datos in filtrados.items():
                    print(f"ID {id_emp}: {datos}")
                break
            elif opcion == 4:
                cantidad = float(input("Ingrese la cantidad máxima de salario: "))
                filtrados = {
                    k: v for k, v in empleados.items() if v[2] < cantidad
                }
                print("Empleados que ganan menos de", cantidad, ":")
                for id_emp, datos in filtrados.items():
                    print(f"ID {id_emp}: {datos}")
                break
            elif opcion == 5:
                print("Saliendo.")
                break
            else:
                print("Ingrese un número entre 1 y 5.")
        except ValueError:
            print("Entrada no válida. Intente de nuevo.")

empleados = {
    1: ("Ana", 30, 2000),
    2: ("Eric", 25, 3500),
    3: ("María", 35, 1200),
    4: ("Dani", 30, 750),
    5: ("Mei", 21, 2500),
    6: ("Pedro", 35, 2000)
}
analizar_empleados(empleados)