"""html-lang: idioma de la página ausente o no válido (WCAG 3.1.1)."""

import re

from ..modelo import Comprobacion
from ._comun import aviso

ID = "html-lang"

# Forma de una etiqueta BCP 47 (no se comprueba contra el registro de la IANA; ver research.md §5).
_BCP47 = re.compile(r"^[A-Za-z]{2,3}(-[A-Za-z0-9]{1,8})*$")


def revisar(doc):
    raiz = doc.elementos("html")
    if not raiz:
        return []  # Fragmento de HTML: no aplica.
    el = raiz[0]
    if _BCP47.match(el.attr("lang").strip()):
        return []
    return [aviso(ID, doc, el)]


COMPROBACION = Comprobacion(ID, (("3.1.1", "A"),), "error", revisar)
