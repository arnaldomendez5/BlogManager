import subprocess


def ejecutar(comando):
    resultado = subprocess.run(
        comando,
        capture_output=True,
        text=True
    )

    if resultado.returncode != 0:
        print("\n❌ Error:")
        print(resultado.stderr)
        return False

    return True


def publicar_github():
    print("\n=== PUBLICAR EN GITHUB ===")

    cambios = subprocess.run(
        ["git", "status", "--porcelain"],
        capture_output=True,
        text=True
    )

    if cambios.stdout.strip() == "":
        print("\n✓ No hay cambios para publicar.")
        return

    print("\nCambios detectados:")
    print(cambios.stdout)

    mensaje = input(
        "\nMensaje del commit: "
    )

    if mensaje.strip() == "":
        mensaje = "Actualización del blog"

    comandos = [
        ["git", "add", "."],
        ["git", "commit", "-m", mensaje],
        ["git", "push"]
    ]

    for comando in comandos:
        print("\nEjecutando:", " ".join(comando))

        if not ejecutar(comando):
            return

    print("\n✓ Blog publicado correctamente en GitHub")
