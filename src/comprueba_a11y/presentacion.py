"""Textos de un aviso en el idioma elegido; lo comparten el informe de texto y el JSON."""

from .comprobaciones import REGISTRO
from .modelo import Aviso
from .textos import t


def criterios(idioma: str, id_: str) -> list[dict]:
    return [{"numero": numero, "nombre": t(idioma, f"wcag.{numero}"), "nivel": nivel}
            for numero, nivel in REGISTRO[id_].criterios]


def textos_aviso(idioma: str, aviso: Aviso) -> dict:
    base = f"comprobacion.{aviso.comprobacion}"
    return {
        "mensaje": t(idioma, f"{base}.titulo", **aviso.datos),
        "explicacion": t(idioma, f"{base}.explicacion", **aviso.datos),
        "correccion": t(idioma, f"{base}.correccion", **aviso.datos),
    }
