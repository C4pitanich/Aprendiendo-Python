def reservar(reservas, fecha, nombre, habitacion, precio):
    if fecha not in reservas:
        reservas[fecha] = []

    for reserva in reservas[fecha]:
        if reserva[1] == habitacion:
            return False

    reservas[fecha].append((nombre, habitacion, precio))
    return True

reservas = {
    "2024-08-15": [("Juan", 101, 150), ("Ana", 102, 180)],
    "2024-08-16": [("Luis", 101, 150)]
}


res1 = hacer_reserva(reservas, "2024-08-15", "Carlos", 102, 160)
print("Reserva 1:", res1)


res2 = hacer_reserva(reservas, "2024-08-15", "Laura", 103, 170)
print("Reserva 2:", res2)

print(f"Reservas actualizadas: {reservas}")