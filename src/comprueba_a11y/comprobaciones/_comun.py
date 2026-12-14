"""Utilidades compartidas por las comprobaciones."""

from ..documento import Elemento
from ..modelo import Aviso


def aviso(id_: str, doc, el: Elemento, **datos) -> Aviso:
    return Aviso(id_, doc.ruta, el.linea, el.columna, el.fuente, datos)
