"""Utilidades comunes de las pruebas."""

from comprueba_a11y.comprobaciones import REGISTRO
from comprueba_a11y.documento import analizar


def avisos(html: str, id_: str):
    """Avisos de una sola comprobación sobre un fragmento de HTML."""
    return REGISTRO[id_].revisar(analizar(html, "prueba.html"))
