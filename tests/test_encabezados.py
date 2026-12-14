import unittest

from ayuda import avisos


class TestEncabezadoSalto(unittest.TestCase):
    def test_orden_correcto(self):
        self.assertEqual(avisos("<h1>a</h1><h2>b</h2><h3>c</h3>", "encabezado-salto"), [])

    def test_salto_de_h2_a_h4(self):
        resultado = avisos("<h1>a</h1>\n<h2>b</h2>\n<h4>c</h4>", "encabezado-salto")
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0].linea, 3)
        self.assertEqual(resultado[0].datos, {"desde": 2, "hasta": 4, "siguiente": 3})

    def test_bajar_de_nivel_es_correcto(self):
        self.assertEqual(avisos("<h1>a</h1><h2>b</h2><h3>c</h3><h4>d</h4><h2>e</h2>",
                                "encabezado-salto"), [])

    def test_sin_encabezados(self):
        self.assertEqual(avisos("<p>Hola</p>", "encabezado-salto"), [])

    def test_encabezados_en_contenedores_distintos(self):
        html = "<header><h1>a</h1></header><main><section><h3>b</h3></section></main>"
        self.assertEqual(len(avisos(html, "encabezado-salto")), 1)


if __name__ == "__main__":
    unittest.main()
