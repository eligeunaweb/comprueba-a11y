"""Textos de la interfaz por idioma. Nunca se devuelve una clave en lugar de un texto."""

from __future__ import annotations

import json
from functools import lru_cache
from importlib.resources import files

IDIOMAS = ("es", "en")


class ClaveDesconocida(KeyError):
    pass


@lru_cache(maxsize=None)
def _cargar(idioma: str) -> dict[str, str]:
    if idioma not in IDIOMAS:
        raise ValueError(f"idioma no disponible: {idioma}")
    ruta = files("comprueba_a11y").joinpath("textos", f"{idioma}.json")
    return json.loads(ruta.read_text("utf-8"))


def t(idioma: str, clave: str, **datos) -> str:
    textos = _cargar(idioma)
    if clave not in textos:
        raise ClaveDesconocida(clave)
    return textos[clave].format(**datos) if datos else textos[clave]
