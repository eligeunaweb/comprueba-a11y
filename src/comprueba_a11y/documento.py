"""Lectura del HTML y construcción de un árbol ligero de elementos con su posición."""

from __future__ import annotations

import re
from html.parser import HTMLParser
from pathlib import Path

# Elementos que nunca tienen contenido ni etiqueta de cierre.
VACIOS = frozenset({
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "param", "source", "track", "wbr",
})

_META_CHARSET = re.compile(rb"""<meta[^>]+charset\s*=\s*["']?([\w-]+)""", re.IGNORECASE)


class ErrorLectura(Exception):
    """No se ha podido leer el archivo. `clave` identifica el motivo en los textos."""

    def __init__(self, clave: str):
        super().__init__(clave)
        self.clave = clave


class Elemento:
    __slots__ = ("etiqueta", "atributos", "linea", "columna", "fuente", "hijos", "padre")

    def __init__(self, etiqueta, atributos, linea, columna, fuente, padre):
        self.etiqueta = etiqueta
        self.atributos = atributos
        self.linea = linea
        self.columna = columna
        self.fuente = fuente
        self.hijos: list[Elemento | str] = []
        self.padre = padre

    def attr(self, nombre: str, defecto: str = "") -> str:
        return self.atributos.get(nombre, defecto)

    def descendientes(self):
        for hijo in self.hijos:
            if isinstance(hijo, Elemento):
                yield hijo
                yield from hijo.descendientes()

    def ancestros(self):
        nodo = self.padre
        while nodo is not None:
            yield nodo
            nodo = nodo.padre

    def texto(self) -> str:
        partes = []
        for hijo in self.hijos:
            partes.append(hijo if isinstance(hijo, str) else hijo.texto())
        return "".join(partes)

    def __repr__(self):
        return f"<{self.etiqueta} l{self.linea}:{self.columna}>"


class Documento:
    def __init__(self, ruta: str, raiz: Elemento, lineas: list[str]):
        self.ruta = ruta
        self.raiz = raiz
        self.lineas = lineas
        self._todos = list(raiz.descendientes())
        self.por_id = {}
        self.labels_por_for = {}
        for el in self._todos:
            id_ = el.atributos.get("id")
            if id_ and id_ not in self.por_id:
                self.por_id[id_] = el
            if el.etiqueta == "label" and el.atributos.get("for"):
                self.labels_por_for.setdefault(el.atributos["for"], []).append(el)

    def elementos(self, etiqueta: str | None = None) -> list[Elemento]:
        """Elementos en orden del documento, opcionalmente filtrados por etiqueta."""
        if etiqueta is None:
            return list(self._todos)
        return [el for el in self._todos if el.etiqueta == etiqueta]


class _Constructor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.raiz = Elemento("#documento", {}, 0, 0, "", None)
        self.pila = [self.raiz]

    def _nuevo(self, tag, attrs):
        linea, desplazamiento = self.getpos()
        atributos = {}
        for nombre, valor in attrs:
            atributos.setdefault(nombre.lower(), "" if valor is None else valor)
        padre = self.pila[-1]
        el = Elemento(tag.lower(), atributos, linea, desplazamiento + 1,
                      self.get_starttag_text() or "", padre)
        padre.hijos.append(el)
        return el

    def handle_starttag(self, tag, attrs):
        el = self._nuevo(tag, attrs)
        if el.etiqueta not in VACIOS:
            self.pila.append(el)

    def handle_startendtag(self, tag, attrs):
        self._nuevo(tag, attrs)

    def handle_endtag(self, tag):
        tag = tag.lower()
        # Cierra hasta la etiqueta abierta del mismo nombre; si no hay ninguna, se ignora.
        for i in range(len(self.pila) - 1, 0, -1):
            if self.pila[i].etiqueta == tag:
                del self.pila[i:]
                return

    def handle_data(self, data):
        self.pila[-1].hijos.append(data)


def analizar(html: str, ruta: str = "<stdin>") -> Documento:
    constructor = _Constructor()
    constructor.feed(html)
    constructor.close()
    return Documento(ruta, constructor.raiz, html.splitlines())


def decodificar(datos: bytes) -> str:
    try:
        return datos.decode("utf-8-sig")
    except UnicodeDecodeError:
        pass
    encontrado = _META_CHARSET.search(datos[:4096])
    if encontrado:
        try:
            return datos.decode(encontrado.group(1).decode("ascii"))
        except (LookupError, UnicodeDecodeError):
            pass
    raise ErrorLectura("codificacion")


def leer_archivo(ruta: Path) -> str:
    if not ruta.exists():
        raise ErrorLectura("no_existe")
    try:
        datos = ruta.read_bytes()
    except OSError:
        raise ErrorLectura("no_legible") from None
    return decodificar(datos)
