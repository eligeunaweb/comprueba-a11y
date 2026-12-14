"""img-alt: imágenes sin texto alternativo (WCAG 1.1.1)."""

from ..modelo import Comprobacion
from ..nombre_accesible import limpiar, oculto
from ._comun import aviso

ID = "img-alt"


def _exenta(el) -> bool:
    return el.attr("role").lower() in ("presentation", "none") or oculto(el)


def _tiene_nombre_aria(el, doc) -> bool:
    if limpiar(el.attr("aria-label")):
        return True
    return any(limpiar(doc.por_id[i].texto()) for i in el.attr("aria-labelledby").split()
               if i in doc.por_id)


def revisar(doc):
    avisos = []
    for el in doc.elementos():
        if el.etiqueta == "img":
            # alt="" es válido: marca la imagen como decorativa.
            falla = "alt" not in el.atributos
        elif el.etiqueta == "input" and el.attr("type").lower() == "image":
            # Un botón de imagen necesita un nombre: alt vacío no sirve.
            falla = not limpiar(el.attr("alt"))
        elif el.etiqueta == "area" and "href" in el.atributos:
            falla = not limpiar(el.attr("alt"))
        else:
            continue
        if falla and not _exenta(el) and not _tiene_nombre_aria(el, doc):
            avisos.append(aviso(ID, doc, el))
    return avisos


COMPROBACION = Comprobacion(ID, (("1.1.1", "A"),), "error", revisar)
