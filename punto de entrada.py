"""
main.py

Archivo principal del proyecto "Cazador de Contraseñas".

Se encarga de iniciar la aplicación, mostrar el mensaje
de bienvenida y ejecutar el juego mediante la clase JuegoCazador.
"""

# Importamos la clase principal encargada de administrar el juego.
from codigo.juego import JuegoCazador


def main():
    """
    Función principal que inicia la ejecución del juego.
    """

    # Mostramos el mensaje de bienvenida.
    print("\n" + "=" * 50)
    print("       BIENVENIDO A CAZADOR DE CONTRASEÑAS")
    print("=" * 50)

    print("\nPrepárate para generar contraseñas,")
    print("descubrir cofres y acumular puntos.")

    # Creamos una instancia del juego.
    juego = JuegoCazador()

    # Iniciamos el desarrollo de las rondas.
    juego.iniciar()


# Punto de entrada de la aplicación.
if __name__ == "__main__":
    main()
