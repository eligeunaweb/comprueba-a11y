"""Salida JSON estable (ver contracts/cli.md). Las claves no cambian con el idioma."""

import json

from . import __version__
from .comprobaciones import REGISTRO
from .modelo import Informe
from .presentacion import criterios, textos_aviso
from .textos import t


def generar(informe: Informe, idioma: str) -> str:
    avisos = []
    for aviso in informe.avisos_ordenados():
        avisos.append({
            "comprobacion": aviso.comprobacion,
            "gravedad": REGISTRO[aviso.comprobacion].gravedad,
            "criterios": criterios(idioma, aviso.comprobacion),
            "archivo": aviso.archivo,
            "linea": aviso.linea,
            "columna": aviso.columna,
            "fragmento": aviso.fragmento,
            **textos_aviso(idioma, aviso),
        })
    datos = {
        "version": __version__,
        "idioma": idioma,
        "archivos_revisados": informe.archivos_revisados,
        "errores_lectura": [{"archivo": archivo, "motivo": t(idioma, f"error.{clave}")}
                            for archivo, clave in informe.errores_lectura],
        "avisos": avisos,
        "recuento": informe.recuento(),
        "aviso_legal": t(idioma, "ui.aviso_legal"),
    }
    return json.dumps(datos, ensure_ascii=False, indent=2)
