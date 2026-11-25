"""
juego.py

Este módulo contiene la clase JuegoCazador, encargada de administrar
el funcionamiento general del proyecto "Cazador de Contraseñas".

Responsabilidades:
- Administrar el puntaje acumulado del jugador.
- Controlar el desarrollo de las rondas.
- Solicitar la longitud de la contraseña.
- Generar y mostrar contraseñas aleatorias.
- Asignar cofres según la validez de la contraseña.
- Capturar y manejar las excepciones del sistema.
- Permitir jugar varias rondas o finalizar la partida.
"""

# Importamos las excepciones personalizadas.
from .excepciones import (
    LongitudInvalidaError,
    DatoNoNumericoError,
    ContrasenaInvalidaError
)

# Importamos las clases encargadas de generar contraseñas y abrir cofres.
from .contrasena import Contraseña
from .cofre import Cofre


class JuegoCazador:
    """
    Clase principal que administra la lógica y el desarrollo
    del juego Cazador de Contraseñas.
    """

    def __init__(self):
        """
        Inicializa el juego con un puntaje acumulado de cero.
        """

        self.puntaje_total = 0
        self.ronda = 0

    def solicitar_longitud(self):
        """
        Solicita al usuario la longitud de la contraseña y comprueba
        que el dato ingresado sea numérico y válido.

        Returns:
            int: Longitud seleccionada por el usuario.

        Raises:
            DatoNoNumericoError: Si el usuario introduce un dato
            que no puede convertirse en número entero.
            LongitudInvalidaError: Si la longitud no cumple
            los límites establecidos.
        """

        # Solicitamos la longitud de la contraseña.
        entrada = input(
            "\nIngrese la longitud de la contraseña (mínimo 8): "
        )

        # Comprobamos que el usuario haya introducido un entero.
        try:
            longitud = int(entrada)
        except ValueError:
            raise DatoNoNumericoError(
                "Debe ingresar un número entero para la longitud."
            )

        # Creamos el objeto para comprobar que la longitud sea válida.
        validador = Contraseña(longitud)

        return validador.longitud

    def jugar_ronda(self):
        """
        Ejecuta una ronda completa del juego.

        Genera una contraseña, muestra su contenido, comprueba
        su validez y asigna el cofre correspondiente.
        """

        self.ronda += 1

        print("\n" + "=" * 50)
        print(f"              RONDA {self.ronda}")
        print("=" * 50)

        try:
            # Solicitamos la longitud deseada.
            longitud = self.solicitar_longitud()

            # Creamos el objeto encargado de generar la contraseña.
            generador = Contraseña(longitud)

            # Generamos una contraseña aleatoria.
            contrasena = generador.generar_contrasena()

            # Mostramos la contraseña generada.
            print("\n¡Contraseña generada correctamente!")
            print(f"Contraseña: {contrasena}")

            # Creamos el objeto encargado de administrar los cofres.
            cofre = Cofre()

            # Intentamos abrir el cofre utilizando la contraseña.
            cofre.abrir_cofre(contrasena, longitud)

            # Mostramos el tipo de cofre obtenido.
            cofre.mostrar_cofre()

            # Actualizamos el puntaje acumulado.
            self.puntaje_total += cofre.puntos

            # Mostramos el puntaje actualizado.
            print(f"\nPuntaje acumulado: {self.puntaje_total} puntos")

        except DatoNoNumericoError as error:
            # Controlamos los errores relacionados con datos no numéricos.
            print(f"\nError de entrada: {error}")

        except LongitudInvalidaError as error:
            # Controlamos las longitudes que no cumplen los requisitos.
            print(f"\nLongitud inválida: {error}")

        except ContrasenaInvalidaError as error:
            # Controlamos los errores de validación de contraseñas.
            print(f"\nContraseña inválida: {error}")

        except Exception as error:
            # Capturamos cualquier otro error inesperado.
            print(f"\nSe produjo un error inesperado: {error}")

    def iniciar(self):
        """
        Inicia el juego y controla las rondas mediante un bucle.
        Permite al usuario continuar jugando o finalizar la partida.
        """

        print("\n" + "=" * 50)
        print("       BIENVENIDO A CAZADOR DE CONTRASEÑAS")
        print("=" * 50)

        print("\nTu objetivo es generar contraseñas seguras y")
        print("descubrir qué tipo de cofre obtienes en cada ronda.")

        print("\nPuntuación de los cofres:")
        print("Común:      +10 puntos")
        print("Raro:       +25 puntos")
        print("Legendario: +50 puntos")
        print("Maldito:    -20 puntos")

        # Controlamos el desarrollo de las partidas.
        while True:

            # Ejecutamos una ronda del juego.
            self.jugar_ronda()

            # Preguntamos si el usuario desea continuar.
            print("\n¿Desea jugar otra ronda?")
            respuesta = input("Escriba S para continuar o N para salir: ")

            # Comprobamos la respuesta del usuario.
            if respuesta.strip().upper() == "S":

                print("\n¡Preparando la siguiente ronda!")

            elif respuesta.strip().upper() == "N":

                # Mostramos el resumen final de la partida.
                print("\n" + "=" * 50)
                print("             FIN DEL JUEGO")
                print("=" * 50)

                print(f"Rondas realizadas: {self.ronda}")
                print(f"Puntaje final: {self.puntaje_total} puntos")

                print("\n¡Gracias por jugar Cazador de Contraseñas!")
                break

            else:
                # Si la respuesta no es válida, solicitamos nuevamente.
                print("\nOpción no válida. Escriba S o N.")

                # Repetimos la pregunta hasta recibir una respuesta válida.
                while respuesta.strip().upper() not in ("S", "N"):

                    respuesta = input(
                        "¿Desea continuar? (S/N): "
                    )

                if respuesta.strip().upper() == "N":

                    print("\n" + "=" * 50)
                    print("             FIN DEL JUEGO")
                    print("=" * 50)

                    print(f"Rondas realizadas: {self.ronda}")
                    print(f"Puntaje final: {self.puntaje_total} puntos")

                    print("\n¡Gracias por jugar Cazador de Contraseñas!")
                    break


# Punto de entrada principal del módulo.
# Permite ejecutar el juego directamente desde este archivo.
if __name__ == "__main__":

    # Creamos una instancia de la clase principal.
    juego = JuegoCazador()

    # Iniciamos la partida.
    juego.iniciar()
