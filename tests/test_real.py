"""Páginas reales (flujo de trabajo de la constitución) y rendimiento (SC-003)."""

import time
import unittest
from pathlib import Path

from comprueba_a11y.cli import revisar
from comprueba_a11y.comprobaciones import COMPROBACIONES
from comprueba_a11y.documento import analizar, leer_archivo
from comprueba_a11y.modelo import Informe

REAL = Path(__file__).parent / "fixtures" / "real"


def informe_de(*rutas):
    informe = Informe()
    revisar([(str(r), lambda r=r: leer_archivo(r)) for r in rutas], COMPROBACIONES, informe)
    return informe


class TestDemoW3C(unittest.TestCase):
    def test_version_inaccesible(self):
        informe = informe_de(REAL / "w3c-bad-antes.html")
        self.assertEqual(informe.recuento(), {"html-lang": 1, "img-alt": 33, "campo-etiqueta": 1,
                                              "enlace-vacio": 7, "enlace-generico": 4})

    def test_version_corregida_sin_falsos_avisos(self):
        informe = informe_de(REAL / "w3c-bad-despues.html")
        self.assertEqual(informe.avisos, [])


class TestRendimiento(unittest.TestCase):
    def test_pagina_de_5000_lineas_en_menos_de_2_segundos(self):
        bloque = ("<section>\n<h2>Producto</h2>\n<img src='p.jpg' alt='Producto'>\n"
                  "<label for='c{n}'>Cantidad</label>\n<input id='c{n}' type='number'>\n"
                  "<a href='/p{n}'>Ver el producto {n}</a>\n<img src='x.png'>\n"
                  "<a href='/m{n}'>Leer más</a>\n<h4>Detalle</h4>\n</section>\n")
        html = "<html lang='es'><body><h1>Tienda</h1>\n" + "".join(
            bloque.format(n=n) for n in range(500)) + "</body></html>"
        self.assertGreaterEqual(html.count("\n"), 5000)
        inicio = time.perf_counter()
        doc = analizar(html)
        avisos = [a for c in COMPROBACIONES for a in c.revisar(doc)]
        duracion = time.perf_counter() - inicio
        self.assertEqual(len(avisos), 1500)
        self.assertLess(duracion, 2.0)


if __name__ == "__main__":
    unittest.main()
