from config import BLOG_PATH, ENTRADAS_PATH, LISTA_JSON

print("Blog:", BLOG_PATH)
print("Entradas:", ENTRADAS_PATH)
print("JSON:", LISTA_JSON)

print("¿Existe el blog?", BLOG_PATH.exists())
print("¿Existe entradas?", ENTRADAS_PATH.exists())
print("¿Existe lista.json?", LISTA_JSON.exists())
