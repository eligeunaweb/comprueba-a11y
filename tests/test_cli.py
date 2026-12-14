import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

from comprueba_a11y.cli import main

FIXTURES = Path(__file__).parent / "fixtures"
CON_FALLOS = str(FIXTURES / "con_fallos.html")
CORRECTA = str(FIXTURES / "correcta.html")
IDS = ["html-lang", "img-alt", "campo-etiqueta", "enlace-vacio", "enlace-generico",
       "encabezado-salto"]


def ejecutar(*args, entrada=None):
    salida, errores = io.StringIO(), io.StringIO()
    stdin_original = sys.stdin
    if entrada is not None:
        sys.stdin = io.StringIO(entrada)
    try:
        with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(errores):
            codigo = main(list(args))
    finally:
        sys.stdin = stdin_original
    return codigo, salida.getvalue(), errores.getvalue()


def ejecutar_json(*args, **kw):
    codigo, salida, _ = ejecutar("--formato", "json", *args, **kw)
    return codigo, json.loads(salida)


class TestUnArchivo(unittest.TestCase):
    """Historia 1."""

    def test_pagina_con_fallos(self):
        codigo, salida, _ = ejecutar(CON_FALLOS)
        self.assertEqual(codigo, 1)
        for linea, criterio in ((2, "3.1.1"), (6, "1.1.1"), (8, "1.3.1"), (10, "2.4.4"),
                                (11, "2.4.4"), (12, "1.3.1")):
            with self.subTest(linea=linea):
                self.assertIn(f"{linea}:", salida)
                self.assertIn(f"WCAG {criterio}", salida)
        self.assertIn("Cómo corregirlo:", salida)
        self.assertIn("no sustituye una revisión manual", salida)

    def test_pagina_correcta(self):
        codigo, salida, _ = ejecutar(CORRECTA)
        self.assertEqual(codigo, 0)
        self.assertIn("No se han encontrado fallos en las comprobaciones realizadas", salida)
        self.assertIn("no sustituye una revisión manual", salida)

    def test_sin_puntuacion_global(self):
        _, salida, _ = ejecutar(CON_FALLOS)
        self.assertNotIn("%", salida)
        self.assertNotIn("puntuación", salida.lower())

    def test_archivo_inexistente(self):
        codigo, _, errores = ejecutar("no_existe.html")
        self.assertEqual(codigo, 2)
        self.assertIn("no_existe.html", errores)
        self.assertIn("no existe", errores)

    def test_sin_rutas(self):
        self.assertEqual(ejecutar()[0], 2)


class TestJson(unittest.TestCase):
    """Historia 2."""

    def test_contrato(self):
        codigo, datos = ejecutar_json(CON_FALLOS)
        self.assertEqual(codigo, 1)
        self.assertEqual(set(datos), {"version", "idioma", "archivos_revisados", "errores_lectura",
                                      "avisos", "recuento", "aviso_legal"})
        self.assertEqual(datos["recuento"], {id_: 1 for id_ in IDS})
        img = next(a for a in datos["avisos"] if a["comprobacion"] == "img-alt")
        self.assertEqual(img["linea"], 6)
        self.assertEqual(img["gravedad"], "error")
        self.assertEqual(img["criterios"],
                         [{"numero": "1.1.1", "nombre": "Contenido no textual", "nivel": "A"}])
        self.assertEqual(img["fragmento"], '<img src="oferta.jpg">')
        for clave in ("archivo", "columna", "mensaje", "explicacion", "correccion"):
            self.assertIn(clave, img)

    def test_claves_iguales_en_ingles(self):
        _, es = ejecutar_json(CON_FALLOS)
        _, en = ejecutar_json("--idioma", "en", CON_FALLOS)
        self.assertEqual(set(es), set(en))
        self.assertEqual(set(es["avisos"][0]), set(en["avisos"][0]))
        self.assertEqual(en["idioma"], "en")
        self.assertNotEqual(es["aviso_legal"], en["aviso_legal"])

    def test_error_de_lectura_en_json(self):
        codigo, datos = ejecutar_json(CORRECTA, "no_existe.html")
        self.assertEqual(codigo, 2)
        self.assertEqual(datos["errores_lectura"][0]["archivo"], "no_existe.html")

    def test_entrada_estandar(self):
        codigo, datos = ejecutar_json("-", entrada="<html lang='es'><img src='a.png'></html>")
        self.assertEqual(codigo, 1)
        self.assertEqual(datos["archivos_revisados"], ["<stdin>"])

    def test_entrada_estandar_en_utf8_aunque_el_sistema_use_otra_codificacion(self):
        # En Windows, sys.stdin usa la codificación antigua (cp1252) aunque lleguen bytes UTF-8.
        bytes_utf8 = "<html lang='es'><a href='/x'>aquí</a></html>".encode("utf-8")
        stdin_original = sys.stdin
        sys.stdin = io.TextIOWrapper(io.BytesIO(bytes_utf8), encoding="cp1252")
        try:
            with contextlib.redirect_stdout(io.StringIO()) as salida:
                codigo = main(["--formato", "json", "-"])
        finally:
            sys.stdin = stdin_original
        datos = json.loads(salida.getvalue())
        self.assertEqual(codigo, 1)
        self.assertEqual(datos["avisos"][0]["mensaje"], "El texto del enlace «aquí» no indica adónde lleva.")

    def test_entrada_estandar_vacia(self):
        self.assertEqual(ejecutar("-", entrada="  \n")[0], 2)


class TestCarpetasEIdioma(unittest.TestCase):
    """Historia 3."""

    def test_carpeta_recursiva(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "sub").mkdir()
            (raiz / "a.html").write_text("<html lang='es'></html>", "utf-8")
            (raiz / "sub" / "b.HTM").write_text("<html></html>", "utf-8")
            (raiz / "notas.txt").write_text("<html></html>", "utf-8")
            codigo, datos = ejecutar_json(tmp)
            self.assertEqual(codigo, 1)
            self.assertEqual(len(datos["archivos_revisados"]), 2)
            self.assertEqual(datos["recuento"], {"html-lang": 1})

    def test_carpeta_sin_html(self):
        with tempfile.TemporaryDirectory() as tmp:
            codigo, salida, errores = ejecutar(tmp)
            self.assertEqual(codigo, 2)
            self.assertIn("No se ha revisado ningún archivo HTML", salida + errores)

    def test_ingles_sin_claves_visibles(self):
        codigo, salida, _ = ejecutar("--idioma", "en", CON_FALLOS, CORRECTA)
        self.assertEqual(codigo, 1)
        self.assertIn("The image has no text alternative", salida)
        self.assertIn("does not replace a manual review", salida)
        self.assertNotIn("comprobacion.", salida)
        self.assertNotIn("ui.", salida)
        self.assertNotIn("Cómo corregirlo", salida)

    def test_desactivar(self):
        _, datos = ejecutar_json("--desactivar", "img-alt,html-lang", CON_FALLOS)
        self.assertNotIn("img-alt", datos["recuento"])
        self.assertNotIn("html-lang", datos["recuento"])
        self.assertIn("campo-etiqueta", datos["recuento"])

    def test_desactivar_id_desconocido(self):
        codigo, _, errores = ejecutar("--desactivar", "inventada", CON_FALLOS)
        self.assertEqual(codigo, 2)
        self.assertIn("inventada", errores)

    def test_listar(self):
        codigo, salida, _ = ejecutar("--listar")
        self.assertEqual(codigo, 0)
        for id_ in IDS:
            self.assertIn(id_, salida)

    def test_version(self):
        codigo, salida, _ = ejecutar("--version")
        self.assertEqual(codigo, 0)
        self.assertIn("0.1.0", salida)


if __name__ == "__main__":
    unittest.main()
