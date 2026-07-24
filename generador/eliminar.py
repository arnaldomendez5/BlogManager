from pathlib import Path
import json

from config import BLOG_PATH


def eliminar_entrada():
    entradas_dir = Path(BLOG_PATH) / "entradas"
    lista_json = entradas_dir / "lista.json"

    if not lista_json.exists():
        print("\nNo existe lista.json")
        input("\nENTER para continuar...")
        return

    with open(lista_json, "r", encoding="utf-8") as f:
        entradas = json.load(f)

    if not entradas:
        print("\nNo hay entradas.")
        input("\nENTER para continuar...")
        return

    print("\n===== ELIMINAR ENTRADA =====\n")

    for i, entrada in enumerate(entradas, start=1):
        print(f"{i}. {entrada['titulo']}")

    try:
        opcion = int(input("\nSeleccione una entrada: ")) - 1

        if opcion < 0 or opcion >= len(entradas):
            raise ValueError

    except ValueError:
        print("\nOpción inválida.")
        input("\nENTER para continuar...")
        return

    entrada = entradas[opcion]

    confirmar = input(
        f"\n¿Eliminar '{entrada['titulo']}'? (s/n): "
    ).lower()

    if confirmar != "s":
        print("\nOperación cancelada.")
        input("\nENTER para continuar...")
        return

    archivo_html = entradas_dir / entrada["archivo"]

    if archivo_html.exists():
        archivo_html.unlink()

    entradas.pop(opcion)

    with open(lista_json, "w", encoding="utf-8") as f:
        json.dump(
            entradas,
            f,
            ensure_ascii=False,
            indent=4
        )

    print("\nEntrada eliminada correctamente.")

    input("\nENTER para continuar...")
