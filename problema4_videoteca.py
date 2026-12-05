# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación (213022)
# Problema 4: Catálogo de videoteca digital
# Estudiante: Diana Marcela Echavarria Pajoy


def contar_titulos_criterios(catalogo, calificacion_minima, anio_limite):
    """
    Recorre la matriz del catálogo y cuenta cuántos títulos cumplen
    al mismo tiempo con la calificación mínima y el año límite.
    """
    contador = 0
    titulos_encontrados = []

    for pelicula in catalogo:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]

        # Verificamos las dos condiciones simultáneamente
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1
            titulos_encontrados.append(pelicula)

    return contador, titulos_encontrados


def mostrar_catalogo(catalogo):
    """Muestra en consola todos los títulos registrados en la matriz."""
    print("=== CATÁLOGO DE VIDEOTECA DIGITAL ===")
    print(f"{'Título':<32} {'Año':<6} {'Calif.':<8} {'Género'}")
    print("-" * 65)
    for fila in catalogo:
        print(f"{fila[0]:<32} {fila[1]:<6} {fila[2]:<8.1f} {fila[3]}")
    print()


def main():
    # Matriz con 8 títulos: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    catalogo_videoteca = [
        ["El viaje de Chihiro", 2001, 8.6, "Animación / Fantasía"],
        ["Interestelar", 2014, 8.7, "Ciencia ficción"],
        ["Coco", 2017, 8.4, "Animación / Familiar"],
        ["Spider-Man: Un nuevo universo", 2018, 8.4, "Animación / Acción"],
        ["Parásitos", 2019, 8.5, "Drama / Suspenso"],
        ["Dune", 2021, 8.0, "Ciencia ficción"],
        ["Oppenheimer", 2023, 8.3, "Drama histórico"],
        ["Intensamente 2", 2024, 7.6, "Animación / Familiar"],
    ]

    # Criterios definidos para evaluar popularidad y actualidad
    calificacion_umbral = 8.2
    anio_limite = 2018

    mostrar_catalogo(catalogo_videoteca)

    total, lista_filtrada = contar_titulos_criterios(
        catalogo_videoteca, calificacion_umbral, anio_limite
    )

    print(
        f"Criterios aplicados: Calificación >= {calificacion_umbral} "
        f"y Año de lanzamiento >= {anio_limite}"
    )
    print("\nTítulos que cumplen ambos criterios:")
    for item in lista_filtrada:
        print(f" - {item[0]} ({item[1]}) | Calificación: {item[2]} | {item[3]}")

    print(f"\nNúmero total de títulos que cumplen con ambos criterios: {total}")


if __name__ == "__main__":
    main()
