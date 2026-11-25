"""
cofre.py

Este módulo contiene la clase Cofre, encargada de asignar
aleatoriamente un tipo de cofre según la validez de la contraseña.

Tipos de cofres:
- Común: +10 puntos.
- Raro: +25 puntos.
- Legendario: +50 puntos.
- Maldito: -20 puntos (cuando la contraseña es inválida).
"""

# Importamos el módulo para realizar selecciones aleatorias.
import secrets

# Importamos la excepción personalizada para validar contraseñas.
from .excepciones import ContrasenaInvalidaError


class Cofre:
    """
    Representa un cofre que puede otorgar o quitar puntos
    dependiendo de la validez de la contraseña.
    """

    # Diccionario con los tipos de cofres disponibles y sus puntos.
    TIPOS_COFRES = {
        "Común": 10,
        "Raro": 25,
        "Legendario": 50
    }

    def __init__(self):
        """
        Inicializa el cofre sin asignar todavía un tipo
        ni una cantidad de puntos.
        """

        self.tipo_cofre = None
        self.puntos = 0

    def abrir_cofre(self, contrasena, longitud):
        """
        Verifica la contraseña y asigna un cofre según el resultado.

        Args:
            contrasena (str): Contraseña que se desea comprobar.
            longitud (int): Longitud esperada de la contraseña.

        Returns:
            Cofre: El objeto con el tipo de cofre y sus puntos.
        """

        try:
            # Importamos la clase encargada de validar contraseñas.
            from .contrasena import Contraseña

            # Creamos un objeto para realizar la validación.
            validador = Contraseña(longitud)

            # Comprobamos que la contraseña cumpla las reglas.
            validador.validar_contrasena(contrasena)

            # Si es válida, seleccionamos aleatoriamente un cofre.
            self.tipo_cofre = secrets.choice(
                list(self.TIPOS_COFRES.keys())
            )

            # Asignamos los puntos correspondientes al cofre.
            self.puntos = self.TIPOS_COFRES[self.tipo_cofre]

        except ContrasenaInvalidaError:
            # Si la contraseña es inválida, asignamos el cofre Maldito.
            self.tipo_cofre = "Maldito"
            self.puntos = -20

        # Devolvemos el objeto con el resultado obtenido.
        return self

    def mostrar_cofre(self):
        """
        Muestra el tipo de cofre obtenido y los puntos asignados.
        """

        # Verificamos que el cofre haya sido abierto previamente.
        if self.tipo_cofre is None:
            print("Todavía no se ha abierto ningún cofre.")
            return

        # Mostramos el resultado de la apertura.
        print("\n========== RESULTADO DEL COFRE ==========")
        print(f"Tipo de cofre: {self.tipo_cofre}")

        if self.puntos > 0:
            print(f"Puntos obtenidos: +{self.puntos}")
        else:
            print(f"Puntos obtenidos: {self.puntos}")

        print("=========================================")
