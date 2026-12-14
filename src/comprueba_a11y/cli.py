"""Línea de comandos (ver contracts/cli.md)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__, informe_json, informe_texto
from .comprobaciones import COMPROBACIONES, REGISTRO
from .documento import ErrorLectura, analizar, decodificar, leer_archivo
from .modelo import Informe
from .textos import IDIOMAS, t

EXTENSIONES = (".html", ".htm")


def _argumentos() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="comprueba-a11y",
        description="Revisa páginas HTML y señala fallos básicos de accesibilidad, "
                    "con su criterio WCAG 2.2.")
    p.add_argument("rutas", nargs="*", metavar="RUTA",
                   help="archivo, carpeta (se revisa de forma recursiva) o - para la entrada estándar")
    p.add_argument("--formato", choices=("texto", "json"), default="texto",
                   help="formato de salida (por defecto: texto)")
    p.add_argument("--idioma", choices=IDIOMAS, default="es",
                   help="idioma de los mensajes (por defecto: es)")
    p.add_argument("--desactivar", default="", metavar="IDS",
                   help="comprobaciones que no se ejecutan, separadas por comas")
    p.add_argument("--listar", action="store_true", help="muestra las comprobaciones y sale")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def _archivos(ruta: Path):
    if ruta.is_dir():
        return sorted(p for p in ruta.rglob("*") if p.is_file() and p.suffix.lower() in EXTENSIONES)
    return [ruta]


def _listar(idioma: str) -> str:
    lineas = []
    for c in COMPROBACIONES:
        criterios = ", ".join(f"WCAG {n} ({nivel})" for n, nivel in c.criterios)
        resumen = t(idioma, f"comprobacion.{c.id}.resumen")
        lineas.append(f"{c.id:<18} {t(idioma, 'ui.' + c.gravedad):<12} {criterios:<32} {resumen}")
    return "\n".join(lineas)


def revisar(fuentes, comprobaciones, informe: Informe) -> None:
    """Revisa cada fuente (nombre, función que devuelve el HTML) y acumula en el informe."""
    for nombre, leer in fuentes:
        try:
            html = leer()
        except ErrorLectura as e:
            informe.errores_lectura.append((nombre, e.clave))
            continue
        doc = analizar(html, nombre)
        informe.archivos_revisados.append(nombre)
        for c in comprobaciones:
            informe.avisos.extend(c.revisar(doc))


def _leer_stdin() -> str:
    # Se leen bytes y se decodifican como un archivo (UTF-8 o el charset declarado),
    # sin depender de la codificación de la consola.
    if hasattr(sys.stdin, "buffer"):
        html = decodificar(sys.stdin.buffer.read())
    else:
        html = sys.stdin.read()
    if not html.strip():
        raise ErrorLectura("entrada_vacia")
    return html


def _salida_utf8() -> None:
    """Escribe siempre en UTF-8: en Windows, al redirigir, Python usaría la codificación antigua."""
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure") and (flujo.encoding or "").lower() != "utf-8":
            flujo.reconfigure(encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    _salida_utf8()
    try:
        args = _argumentos().parse_args(argv)
    except SystemExit as salida:  # --version, --help o error de uso (argparse sale con 2)
        return int(salida.code or 0)
    idioma = args.idioma

    if args.listar:
        print(_listar(idioma))
        return 0

    desactivadas = [i.strip() for i in args.desactivar.split(",") if i.strip()]
    for id_ in desactivadas:
        if id_ not in REGISTRO:
            print(t(idioma, "ui.id_desconocido", id=id_), file=sys.stderr)
            return 2
    comprobaciones = [c for c in COMPROBACIONES if c.id not in desactivadas]

    if not args.rutas:
        print(t(idioma, "ui.sin_rutas"), file=sys.stderr)
        return 2

    fuentes = []
    for ruta in args.rutas:
        if ruta == "-":
            fuentes.append(("<stdin>", _leer_stdin))
        else:
            for archivo in _archivos(Path(ruta)):
                nombre = ruta if archivo == Path(ruta) else str(archivo)
                fuentes.append((nombre, lambda a=archivo: leer_archivo(a)))

    informe = Informe()
    revisar(fuentes, comprobaciones, informe)

    if args.formato == "texto":
        for archivo, clave in informe.errores_lectura:
            print(t(idioma, "ui.no_leido", archivo=archivo, motivo=t(idioma, f"error.{clave}")),
                  file=sys.stderr)
        print(informe_texto.generar(informe, idioma))
    else:
        print(informe_json.generar(informe, idioma))
    return informe.codigo_salida()
