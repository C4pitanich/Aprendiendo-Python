def configurar_perfiles(usuarios, **kwargs):
    config = {}
    configuraciones = list(kwargs.values())
    for usuario in usuarios:
        config[usuario] = configuraciones.copy()
    return config

usuarios = ["Ana", "Luis", "María"]
configuraciones = configurar_perfiles(usuarios, idioma="es", modo_oscuro=True, notificaciones=False)
print(f"configuraciones aplicadas: {configuraciones}")