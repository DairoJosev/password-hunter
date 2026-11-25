"""
excepciones.py

Este módulo contiene las excepciones personalizadas del proyecto
'Cazador de Contraseñas'.

Permite controlar errores específicos durante la validación de
longitudes, datos numéricos y contraseñas.
"""

class LongitudInvalidaError(Exception):
    """
    Se genera cuando la longitud solicitada para la contraseña
    es menor a 8 caracteres o supera el máximo permitido de
    caracteres únicos disponibles.
    """
    def __init__(self, mensaje="La longitud debe ser mínimo de 8 caracteres y no superar el máximo de caracteres únicos disponibles."):
        super().__init__(mensaje)


class DatoNoNumericoError(Exception):
    """
    Se genera cuando el usuario introduce un dato que no puede
    convertirse en un valor numérico.
    """
    def __init__(self, mensaje="El dato ingresado debe ser un número válido."):
        super().__init__(mensaje)


class ContrasenaInvalidaError(Exception):
    """
    Se genera cuando una contraseña no cumple con las reglas
    de seguridad establecidas por el sistema.
    """
    def __init__(self, mensaje="La contraseña no cumple con las reglas de seguridad establecidas."):
        super().__init__(mensaje)
