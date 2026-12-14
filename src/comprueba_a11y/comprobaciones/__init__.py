"""Registro de comprobaciones, en el orden en que se muestran."""

from __future__ import annotations

from ..modelo import Comprobacion
from . import campos, encabezados, enlaces, idioma, imagenes

COMPROBACIONES: list[Comprobacion] = [
    idioma.COMPROBACION,
    imagenes.COMPROBACION,
    campos.COMPROBACION,
    enlaces.VACIO,
    enlaces.GENERICO,
    encabezados.COMPROBACION,
]

REGISTRO: dict[str, Comprobacion] = {c.id: c for c in COMPROBACIONES}
