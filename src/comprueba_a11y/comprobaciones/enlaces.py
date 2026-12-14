"""enlace-vacio y enlace-generico (WCAG 2.4.4 y 4.1.2)."""

import unicodedata

from ..modelo import Comprobacion
from ..nombre_accesible import nombre_accesible, oculto
from ._comun import aviso

ID_VACIO = "enlace-vacio"
ID_GENERICO = "enlace-generico"

# Lista cerrada de textos genéricos (FR-005). Se comparan ya normalizados.
GENERICOS = ("pincha aqui", "haz clic aqui", "leer mas", "mas informacion", "aqui",
             "click here", "read more", "more", "here")


def normalizar(texto: str) -> str:
    """Minúsculas, sin tildes, sin puntuación y con espacios simples."""
    sin_tildes = "".join(c for c in unicodedata.normalize("NFKD", texto)
                         if not unicodedata.combining(c))
    solo_letras = "".join(c if c.isalnum() else " " for c in sin_tildes.lower())
    return " ".join(solo_letras.split())


def _enlaces(doc):
    for el in doc.elementos("a"):
        if "href" in el.atributos and not oculto(el):
            yield el


def revisar_vacio(doc):
    return [aviso(ID_VACIO, doc, el) for el in _enlaces(doc) if not nombre_accesible(el, doc)]


def revisar_generico(doc):
    avisos = []
    for el in _enlaces(doc):
        nombre = nombre_accesible(el, doc)
        if nombre and normalizar(nombre) in GENERICOS:
            avisos.append(aviso(ID_GENERICO, doc, el, texto=nombre))
    return avisos


VACIO = Comprobacion(ID_VACIO, (("2.4.4", "A"), ("4.1.2", "A")), "error", revisar_vacio)
GENERICO = Comprobacion(ID_GENERICO, (("2.4.4", "A"),), "advertencia", revisar_generico)
