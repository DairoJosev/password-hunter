"""
contrasena.py

Este módulo contiene la clase Contraseña, encargada de generar
y validar contraseñas aleatorias mediante Programación Orientada
a Objetos.

Las contraseñas generadas deben cumplir las siguientes condiciones:
- Tener una longitud mínima de 8 caracteres.
- Contener al menos una letra mayúscula.
- Contener al menos una letra minúscula.
- Contener al menos un número.
- Contener al menos un carácter especial permitido.
- No contener caracteres repetidos.
- Tener un orden completamente aleatorio.
"""

# Importamos los módulos necesarios.
import secrets
import string

# Importamos las excepciones personalizadas del proyecto.
from .excepciones import (
    LongitudInvalidaError,
    ContrasenaInvalidaError
)

class Contraseña:
    """
    Clase encargada de generar y validar contraseñas seguras.
    """

    # Definimos los caracteres especiales permitidos.
    CARACTERES_ESPECIALES = "¿¡?=)(/¨*+-%&$#!"

    # Establecemos los conjuntos de caracteres disponibles.
    MAYUSCULAS = string.ascii_uppercase
    MINUSCULAS = string.ascii_lowercase
    NUMEROS = string.digits

    # Combinamos todos los caracteres permitidos.
    CARACTERES_DISPONIBLES = (
        MAYUSCULAS +
        MINUSCULAS +
        NUMEROS +
        CARACTERES_ESPECIALES
    )

    def __init__(self, longitud):
        """
        Inicializa el objeto y verifica que la longitud solicitada
        cumpla con los límites establecidos.

        Args:
            longitud (int): Cantidad de caracteres de la contraseña.
        """

        # Comprobamos que la longitud sea un número entero.
        if isinstance(longitud, bool) or not isinstance(longitud, int):
            raise LongitudInvalidaError(
                "La longitud debe ser un número entero."
            )

        # Verificamos la longitud mínima y máxima permitida.
        if longitud < 8 or longitud > len(self.CARACTERES_DISPONIBLES):
            raise LongitudInvalidaError(
                f"La longitud debe estar entre 8 y "
                f"{len(self.CARACTERES_DISPONIBLES)} caracteres."
            )

        self.longitud = longitud
        self.contrasena = ""

    def generar_contrasena(self):
        """
        Genera una contraseña aleatoria que cumple todas las
        condiciones de seguridad establecidas.

        Returns:
            str: Contraseña generada.
        """

        # Seleccionamos obligatoriamente un carácter de cada grupo.
        caracteres_obligatorios = [
            secrets.choice(self.MAYUSCULAS),
            secrets.choice(self.MINUSCULAS),
            secrets.choice(self.NUMEROS),
            secrets.choice(self.CARACTERES_ESPECIALES)
        ]

        # Excluimos los caracteres que ya fueron seleccionados
        # para garantizar que no existan caracteres repetidos.
        caracteres_restantes = (
            set(self.CARACTERES_DISPONIBLES)
            - set(caracteres_obligatorios)
        )

        # Calculamos cuántos caracteres adicionales necesitamos.
        cantidad_adicional = self.longitud - len(caracteres_obligatorios)

        # Seleccionamos caracteres adicionales sin repetir.
        caracteres_adicionales = secrets.SystemRandom().sample(
            sorted(caracteres_restantes),
            cantidad_adicional
        )

        # Combinamos todos los caracteres seleccionados.
        caracteres_finales = caracteres_obligatorios + caracteres_adicionales

        # Mezclamos aleatoriamente el orden de los caracteres.
        secrets.SystemRandom().shuffle(caracteres_finales)

        # Convertimos la lista de caracteres en una cadena.
        self.contrasena = "".join(caracteres_finales)

        # Validamos la contraseña antes de devolverla.
        self.validar_contrasena(self.contrasena)

        return self.contrasena

    def validar_contrasena(self, contrasena):
        """
        Comprueba que una contraseña cumpla todas las reglas
        de seguridad establecidas.

        Args:
            contrasena (str): Contraseña que se desea validar.

        Raises:
            ContrasenaInvalidaError: Si la contraseña incumple
            alguna de las condiciones de seguridad.

        Returns:
            bool: True si la contraseña es válida.
        """

        # Verificamos que el dato sea una cadena de texto.
        if not isinstance(contrasena, str):
            raise ContrasenaInvalidaError(
                "La contraseña debe ser una cadena de texto."
            )

        # Comprobamos que tenga al menos 8 caracteres.
        if len(contrasena) < 8:
            raise ContrasenaInvalidaError(
                "La contraseña debe tener mínimo 8 caracteres."
            )

        # Comprobamos que no existan caracteres repetidos.
        if len(contrasena) != len(set(contrasena)):
            raise ContrasenaInvalidaError(
                "La contraseña no debe contener caracteres repetidos."
            )

        # Verificamos que todos los caracteres estén permitidos.
        if any(c not in self.CARACTERES_DISPONIBLES for c in contrasena):
            raise ContrasenaInvalidaError(
                "La contraseña contiene caracteres no permitidos."
            )

        # Comprobamos la presencia de al menos una mayúscula.
        if not any(c in self.MAYUSCULAS for c in contrasena):
            raise ContrasenaInvalidaError(
                "La contraseña debe contener al menos una mayúscula."
            )

        # Comprobamos la presencia de al menos una minúscula.
        if not any(c in self.MINUSCULAS for c in contrasena):
            raise ContrasenaInvalidaError(
                "La contraseña debe contener al menos una minúscula."
            )

        # Comprobamos la presencia de al menos un número.
        if not any(c in self.NUMEROS for c in contrasena):
            raise ContrasenaInvalidaError(
                "La contraseña debe contener al menos un número."
            )

        # Comprobamos la presencia de al menos un carácter especial.
        if not any(c in self.CARACTERES_ESPECIALES for c in contrasena):
            raise ContrasenaInvalidaError(
                "La contraseña debe contener al menos un carácter especial."
            )

        # Si todas las condiciones se cumplen, la contraseña es válida.
        return True
