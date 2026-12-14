"""Salida legible para personas (FR-009, FR-012, FR-013)."""

from .comprobaciones import REGISTRO
from .modelo import Informe
from .presentacion import criterios, textos_aviso
from .textos import t


def generar(informe: Informe, idioma: str) -> str:
    lineas: list[str] = []
    archivo_actual = None
    for aviso in informe.avisos_ordenados():
        if aviso.archivo != archivo_actual:
            if archivo_actual is not None:
                lineas.append("")
            lineas.append(aviso.archivo)
            archivo_actual = aviso.archivo
        textos = textos_aviso(idioma, aviso)
        gravedad = t(idioma, f"ui.{REGISTRO[aviso.comprobacion].gravedad}")
        lineas.append(f"  {aviso.linea}:{aviso.columna}  {gravedad}  [{aviso.comprobacion}]  "
                      f"{textos['mensaje']}")
        sangria = " " * 6
        lineas.append(sangria + aviso.fragmento)
        for c in criterios(idioma, aviso.comprobacion):
            lineas.append(sangria + t(idioma, "ui.criterio", **c))
        lineas.append(sangria + textos["explicacion"])
        lineas.append(sangria + t(idioma, "ui.como_corregir", correccion=textos["correccion"]))

    if lineas:
        lineas.append("")
    n_archivos = len(informe.archivos_revisados)
    if not informe.archivos_revisados:
        lineas.append(t(idioma, "ui.ninguno_revisado"))
    elif informe.avisos:
        lineas.append(t(idioma, "ui.resumen", total=len(informe.avisos), archivos=n_archivos))
        for id_, cantidad in sorted(informe.recuento().items(), key=lambda par: list(REGISTRO).index(par[0])):
            lineas.append(f"  {id_}: {cantidad}")
    else:
        lineas.append(t(idioma, "ui.sin_fallos", archivos=n_archivos))
    lineas.append("")
    lineas.append(t(idioma, "ui.aviso_legal"))
    return "\n".join(lineas)
