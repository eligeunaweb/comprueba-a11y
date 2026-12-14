"""encabezado-salto: saltos de nivel entre encabezados (WCAG 1.3.1)."""

from ..modelo import Comprobacion
from ._comun import aviso

ID = "encabezado-salto"
NIVELES = {f"h{n}": n for n in range(1, 7)}


def revisar(doc):
    avisos = []
    anterior = None
    for el in doc.elementos():
        nivel = NIVELES.get(el.etiqueta)
        if nivel is None:
            continue
        # Bajar de nivel (h4 → h2) es correcto; subir más de uno no.
        if anterior is not None and nivel > anterior + 1:
            avisos.append(aviso(ID, doc, el, desde=anterior, hasta=nivel, siguiente=anterior + 1))
        anterior = nivel
    return avisos


COMPROBACION = Comprobacion(ID, (("1.3.1", "A"),), "advertencia", revisar)
