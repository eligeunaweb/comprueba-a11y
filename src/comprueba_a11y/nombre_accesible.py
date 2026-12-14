"""Cálculo simplificado del nombre accesible (ver research.md §3).

No implementa el algoritmo completo del W3C (Accessible Name and Description Computation);
cubre los casos que necesitan las comprobaciones de esta versión.
"""

from __future__ import annotations

import re

from .documento import Documento, Elemento

CAMPOS = frozenset({"input", "select", "textarea"})
_ESPACIOS = re.compile(r"\s+")


def limpiar(texto: str) -> str:
    return _ESPACIOS.sub(" ", texto).strip()


def oculto(el: Elemento) -> bool:
    return el.attr("aria-hidden").lower() == "true" or "hidden" in el.atributos


def texto_visible(el: Elemento) -> str:
    """Texto del contenido, con el alt de las imágenes y sin lo oculto a tecnologías de apoyo."""
    partes = []
    for hijo in el.hijos:
        if isinstance(hijo, str):
            partes.append(hijo)
        elif oculto(hijo):
            continue
        elif hijo.etiqueta == "img":
            partes.append(" " + hijo.attr("alt") + " ")
        elif hijo.etiqueta in ("script", "style", "template"):
            continue
        else:
            partes.append(texto_visible(hijo))
    return "".join(partes)


def nombre_accesible(el: Elemento, doc: Documento) -> str:
    ids = el.attr("aria-labelledby").split()
    if ids:
        nombre = limpiar(" ".join(texto_visible(doc.por_id[i]) for i in ids if i in doc.por_id))
        if nombre:
            return nombre

    nombre = limpiar(el.attr("aria-label"))
    if nombre:
        return nombre

    if el.etiqueta in CAMPOS:
        etiquetas = list(doc.labels_por_for.get(el.attr("id"), [])) if el.attr("id") else []
        etiquetas += [a for a in el.ancestros() if a.etiqueta == "label"]
        nombre = limpiar(" ".join(texto_visible(e) for e in etiquetas))
        if nombre:
            return nombre
    elif el.etiqueta in ("a", "button"):
        nombre = limpiar(texto_visible(el))
        if nombre:
            return nombre

    return limpiar(el.attr("title"))
