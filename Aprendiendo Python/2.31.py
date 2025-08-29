def publicar(usuario, texto, etiquetas=None, **kwargs):
    if etiquetas is None:
        etiquetas = []
    publicacion = {
        "usuario": usuario,
        "texto": texto,
        "etiquetas": etiquetas
    }
    publicacion.update(kwargs)
    return publicacion

post = publicar("Juan", "Mi primer post!", etiquetas=["#hola", "#primerPost"], visibilidad="publica", likes=100)
print(post)
