import webbrowser
from pathlib import Path

from config import BLOG_PATH


def vista_previa():
    entradas = Path(BLOG_PATH) / "entradas"

    print("\n=== VISTA PREVIA ===\n")

    archivos = list(entradas.glob("*.html"))

    if not archivos:
        print("No hay entradas disponibles.")
        input("\nENTER para continuar...")
        return

    for i, archivo in enumerate(archivos, start=1):
        print(f"{i}. {archivo.name}")

    try:
        opcion = int(input("\nSeleccione una entrada: ")) - 1
        archivo = archivos[opcion]

    except (ValueError, IndexError):
        print("Opción inválida.")
        input("\nENTER para continuar...")
        return

    ruta = archivo.resolve()

    webbrowser.open(ruta.as_uri())

    print("\nVista previa abierta en el navegador.")
    input("\nENTER para continuar...")
