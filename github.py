import subprocess


def publicar_github():
    print("\n=== PUBLICAR EN GITHUB ===")

    confirmar = input("¿Desea subir los cambios? (s/n): ")

    if confirmar.lower() != "s":
        print("Cancelado.")
        return

    comandos = [
        ["git", "add", "."],
        ["git", "commit", "-m", "Actualización automática del blog"],
        ["git", "push"]
    ]

    for comando in comandos:
        resultado = subprocess.run(comando)

        if resultado.returncode != 0:
            print("Error ejecutando:", " ".join(comando))
            return

    print("\n✓ Blog actualizado en GitHub")
