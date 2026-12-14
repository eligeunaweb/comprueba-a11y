import unittest

from ayuda import avisos


class TestEnlaceVacio(unittest.TestCase):
    def test_enlace_sin_texto_es_fallo(self):
        self.assertEqual(len(avisos("<a href='/carrito'></a>", "enlace-vacio")), 1)

    def test_enlace_con_icono_oculto_es_fallo(self):
        html = "<a href='/carrito'><i class='icono' aria-hidden='true'></i></a>"
        self.assertEqual(len(avisos(html, "enlace-vacio")), 1)

    def test_enlace_con_imagen_con_alt_es_correcto(self):
        self.assertEqual(avisos("<a href='/'><img src='l.png' alt='Inicio'></a>", "enlace-vacio"), [])

    def test_enlace_con_imagen_sin_alt_es_fallo(self):
        self.assertEqual(len(avisos("<a href='/'><img src='l.png'></a>", "enlace-vacio")), 1)

    def test_aria_label_da_nombre(self):
        self.assertEqual(avisos("<a href='/carrito' aria-label='Carrito'></a>", "enlace-vacio"), [])

    def test_ancla_sin_href_no_aplica(self):
        self.assertEqual(avisos("<a name='arriba'></a>", "enlace-vacio"), [])


class TestEnlaceGenerico(unittest.TestCase):
    GENERICOS = ["pincha aquí", "haz clic aquí", "leer más", "más información", "aquí",
                 "click here", "read more", "more", "here"]

    def test_textos_genericos_son_advertencia(self):
        for texto in self.GENERICOS:
            with self.subTest(texto=texto):
                resultado = avisos(f"<a href='/x'>{texto}</a>", "enlace-generico")
                self.assertEqual(len(resultado), 1)
                self.assertEqual(resultado[0].datos["texto"], texto)

    def test_mayusculas_espacios_y_puntuacion_no_cambian_nada(self):
        for texto in ("  Leer   MÁS ", "Leer más…", "Leer mas", "Read more »", "Aquí."):
            with self.subTest(texto=texto):
                self.assertEqual(len(avisos(f"<a href='/x'>{texto}</a>", "enlace-generico")), 1)

    def test_texto_descriptivo_es_correcto(self):
        html = "<a href='/x'>Leer más sobre la devolución</a>"
        self.assertEqual(avisos(html, "enlace-generico"), [])

    def test_aria_label_descriptivo_corrige_el_texto_generico(self):
        html = "<a href='/x' aria-label='Leer más sobre la devolución'>Leer más</a>"
        self.assertEqual(avisos(html, "enlace-generico"), [])


if __name__ == "__main__":
    unittest.main()
