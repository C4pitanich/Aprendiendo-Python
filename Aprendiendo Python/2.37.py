def analizar_tendencias(hashtags, tendencias, minimo=100):
    hashtags_destacados = []

    for hashtag, frecuencia in tendencias:
        if frecuencia > minimo and hashtag in hashtags:
            hashtags_destacados.append(hashtag)

    return hashtags_destacados


hashtags = ["#verano", "#moda", "#viajes", "#verano", "#moda", "#tecnologia"]
tendencias = [("#verano", 120), ("#moda", 80), ("#tecnologia", 150)]

destacados = analizar_tendencias(hashtags, tendencias, minimo=100)
print(destacados)