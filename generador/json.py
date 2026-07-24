import json
from datetime import date
from config import LISTA_JSON


def actualizar_lista(datos):

    if LISTA_JSON.exists():
        with open(LISTA_JSON, "r", encoding="utf-8") as archivo:
            lista = json.load(archivo)
    else:
        lista = []

    nueva_entrada = {
        "archivo": datos["slug"] + ".html",
        "titulo": datos["titulo"],
        "resumen": datos["descripcion"],
        "fecha": str(date.today()),
        "etiquetas": [
            etiqueta.strip()
            for etiqueta in datos["tags"].split(",")
        ]
    }

    lista.append(nueva_entrada)

    with open(LISTA_JSON, "w", encoding="utf-8") as archivo:
        json.dump(lista, archivo, indent=4, ensure_ascii=False)
