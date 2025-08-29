def crear_perfil(**kwargs):
    return kwargs

p = crear_perfil(nombre = "Cappa", edad = 25, email = "juan@mail.com", ciudad = "Mendoza")
print(f"Perfil creado:\n {p}")