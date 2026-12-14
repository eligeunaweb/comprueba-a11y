import unittest

from ayuda import avisos


class TestImgAlt(unittest.TestCase):
    def test_img_sin_alt_es_fallo(self):
        resultado = avisos("<p>\n<img src='logo.png'>\n</p>", "img-alt")
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0].linea, 2)
        self.assertEqual(resultado[0].fragmento, "<img src='logo.png'>")

    def test_alt_vacio_es_decorativa_y_correcta(self):
        self.assertEqual(avisos("<img src='raya.png' alt=''>", "img-alt"), [])

    def test_alt_con_texto_es_correcta(self):
        self.assertEqual(avisos("<img src='l.png' alt='Logotipo de la tienda'>", "img-alt"), [])

    def test_presentacion_u_oculta_no_exige_alt(self):
        self.assertEqual(avisos("<img src='a.png' role='presentation'>", "img-alt"), [])
        self.assertEqual(avisos("<img src='a.png' role='none'>", "img-alt"), [])
        self.assertEqual(avisos("<img src='a.png' aria-hidden='true'>", "img-alt"), [])

    def test_aria_label_da_nombre(self):
        self.assertEqual(avisos("<img src='a.png' aria-label='Mapa'>", "img-alt"), [])

    def test_input_image_sin_alt_es_fallo(self):
        self.assertEqual(len(avisos("<input type='image' src='ir.png'>", "img-alt")), 1)

    def test_area_sin_alt_es_fallo(self):
        html = "<map name='m'><area href='/norte' shape='rect' coords='0,0,1,1'></map>"
        self.assertEqual(len(avisos(html, "img-alt")), 1)


if __name__ == "__main__":
    unittest.main()
