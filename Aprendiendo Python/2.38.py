def actualizar_suscripcion(suscripciones, usuario, suscripcion, **kwargs):
    if usuario not in suscripciones:
        suscripciones[usuario] = []

    if suscripcion not in suscripciones[usuario]:
        suscripciones[usuario].append(suscripcion)

    if kwargs:
        print(f"Opciones adicionales para {usuario}: {kwargs}")

    return suscripciones

suscripciones = {
    "Jose": ["mensual", "anual"],
    "Ana": ["mensual"]
}

actualizado = actualizar_suscripcion(suscripciones, usuario="Luis", suscripcion="mensual", auto_renovacion=True)

print(f"Historial de suscripciones actualizado: {actualizado}")
