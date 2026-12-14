"""campo-etiqueta: campos de formulario sin nombre accesible (WCAG 1.3.1 y 4.1.2)."""

from ..modelo import Comprobacion
from ..nombre_accesible import nombre_accesible
from ._comun import aviso

ID = "campo-etiqueta"

# Estos tipos de input no necesitan etiqueta: están ocultos o su nombre sale de value/alt.
SIN_ETIQUETA = frozenset({"hidden", "submit", "button", "reset", "image"})


def _describir(el) -> str:
    partes = [el.etiqueta]
    if el.etiqueta == "input":
        partes.append(f'type="{el.attr("type") or "text"}"')
    if el.attr("name"):
        partes.append(f'name="{el.attr("name")}"')
    return " ".join(partes)


def revisar(doc):
    avisos = []
    for el in doc.elementos():
        if el.etiqueta not in ("input", "select", "textarea"):
            continue
        if el.etiqueta == "input" and el.attr("type").lower() in SIN_ETIQUETA:
            continue
        if not nombre_accesible(el, doc):
            avisos.append(aviso(ID, doc, el, campo=_describir(el)))
    return avisos


COMPROBACION = Comprobacion(ID, (("1.3.1", "A"), ("4.1.2", "A")), "error", revisar)
