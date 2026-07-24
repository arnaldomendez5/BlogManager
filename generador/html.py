from pathlib import Path
from jinja2 import Environment, FileSystemLoader

from config import ENTRADAS_PATH

env = Environment(loader=FileSystemLoader("templates"))


def generar_html(datos):
    plantilla = env.get_template("entrada.html")

    html = plantilla.render(**datos)

    archivo = ENTRADAS_PATH / f"{datos['slug']}.html"

    with open(archivo, "w", encoding="utf-8") as f:
        f.write(html)

    return archivo
