from generador.entrada import nueva_entrada
from generador.editor import editar_entrada
from generador.eliminar import eliminar_entrada

def mostrar_menu():
    print("\n" + "=" * 45)
    print("        ADMINISTRADOR DEL BLOG")
    print("=" * 45)
    print("1. Nueva entrada")
    print("2. Editar entrada")
    print("3. Eliminar entrada")
    print("4. Configuración")
    print("5. Salir")
    print("=" * 45)


def main():
    while True:
        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nueva_entrada()

        elif opcion == "2":
            editar_entrada()

        elif opcion == "3":
            eliminar_entrada()

        elif opcion == "4":
            print("\nConfiguración (próximamente).")

        elif opcion == "5":
            print("\nHasta luego.")
            break

        else:
            print("\nOpción no válida.")


if __name__ == "__main__":
    main()
