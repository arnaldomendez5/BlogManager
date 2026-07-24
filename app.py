from generador.entrada import nueva_entrada
from generador.editor import editar_entrada
from generador.eliminar import eliminar_entrada
from generador.preview import vista_previa


def mostrar_menu():
    print("\n" + "=" * 45)
    print("        ADMINISTRADOR DEL BLOG")
    print("=" * 45)
    print("1. Nueva entrada")
    print("2. Editar entrada")
    print("3. Eliminar entrada")
    print("4. Vista previa")
    print("5. Configuración")
    print("6. Salir")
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
            vista_previa()

        elif opcion == "5":
            print("\nConfiguración (próximamente).")

        elif opcion == "6":
            print("\nHasta luego.")
            break

        else:
            print("\nOpción no válida.")


if __name__ == "__main__":
    main()
