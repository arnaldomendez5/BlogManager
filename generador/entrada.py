from slugify import slugify
from datetime import date

from generador.html import generar_html
from generador.json import actualizar_lista


def nueva_entrada():
    print("\n=== NUEVA ENTRADA ===")

    titulo = input("Título: ")
    autor = input("Autor: ")
    descripcion = input("Descripción: ")
    categoria = input("Categoría: ")
    tags = input("Tags (separados por comas): ")
    imagen = input("Imagen destacada: ")

    slug = slugify(titulo)

    datos = {
        "titulo": titulo,
        "autor": autor,
        "descripcion": descripcion,
        "categoria": categoria,
        "imagen": imagen,
        "slug": slug,
        "fecha": str(date.today()),
        "contenido": descripcion,
        "etiquetas": [
            etiqueta.strip()
            for etiqueta in tags.split(",")
        ],
        "tags": tags
    }

    archivo = generar_html(datos)

    actualizar_lista(datos)

    print("\n" + "=" * 40)
    print("ENTRADA CREADA")
    print("=" * 40)

    print(f"Título: {titulo}")
    print(f"Archivo: {archivo}")

    input("\nPresione ENTER para volver al menú...")
