from pathlib import Path
import subprocess

from config import BLOG_PATH


def editar_entrada():
    """
    Muestra las entradas disponibles y abre la seleccionada
    con el programa predeterminado del sistema.
    """

    carpeta = Path(BLOG_PATH) / "entradas"

    archivos = sorted(carpeta.glob("*.html"))

    if not archivos:
        print("\nNo hay entradas disponibles.")
        input("\nENTER para continuar...")
        return

    print("\n===== ENTRADAS DISPONIBLES =====\n")

    for i, archivo in enumerate(archivos, start=1):
        print(f"{i}. {archivo.stem}")

    print()

    try:
        opcion = int(input("Seleccione una entrada: "))

        if opcion < 1 or opcion > len(archivos):
            raise ValueError

    except ValueError:
        print("\nOpción inválida.")
        input("\nENTER para continuar...")
        return

    archivo = archivos[opcion - 1]

    print(f"\nAbriendo {archivo.name}...\n")

    subprocess.Popen(["xdg-open", str(archivo)])
