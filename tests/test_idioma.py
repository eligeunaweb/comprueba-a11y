import unittest

from ayuda import avisos


class TestHtmlLang(unittest.TestCase):
    def test_sin_lang_es_fallo(self):
        resultado = avisos("<!doctype html>\n<html>\n<body></body></html>", "html-lang")
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0].linea, 2)

    def test_lang_vacio_es_fallo(self):
        self.assertEqual(len(avisos("<html lang=''></html>", "html-lang")), 1)

    def test_lang_valido(self):
        for valor in ("es", "es-ES", "en-GB", "ca", "eu", "gl", "zh-Hant-TW"):
            with self.subTest(valor=valor):
                self.assertEqual(avisos(f"<html lang='{valor}'></html>", "html-lang"), [])

    def test_lang_no_valido(self):
        for valor in ("español", "es_ES", "e", "-es"):
            with self.subTest(valor=valor):
                self.assertEqual(len(avisos(f"<html lang='{valor}'></html>", "html-lang")), 1)

    def test_fragmento_sin_html_no_aplica(self):
        self.assertEqual(avisos("<p>Hola</p>", "html-lang"), [])


if __name__ == "__main__":
    unittest.main()
