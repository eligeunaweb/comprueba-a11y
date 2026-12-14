import unittest

from comprueba_a11y.documento import analizar
from comprueba_a11y.nombre_accesible import nombre_accesible


class TestArbol(unittest.TestCase):
    def test_linea_y_columna(self):
        doc = analizar("<p>\n  <img src='a.png'>\n</p>")
        img = doc.elementos("img")[0]
        self.assertEqual(img.linea, 2)
        self.assertEqual(img.columna, 3)

    def test_elementos_vacios_no_contienen_lo_siguiente(self):
        doc = analizar("<p><img src='a.png'>texto<br>más</p>")
        p = doc.elementos("p")[0]
        self.assertEqual(p.texto(), "textomás")
        self.assertEqual(doc.elementos("img")[0].hijos, [])

    def test_etiquetas_sin_cerrar_no_rompen(self):
        doc = analizar("<div><a href='/'>uno<span>dos</div><a href='/b'>tres</a>")
        enlaces = doc.elementos("a")
        self.assertEqual(len(enlaces), 2)
        self.assertEqual(enlaces[1].texto(), "tres")

    def test_atributo_sin_valor(self):
        doc = analizar("<input required>")
        self.assertEqual(doc.elementos("input")[0].atributos["required"], "")

    def test_indice_por_id(self):
        doc = analizar("<span id='x'>Hola</span>")
        self.assertEqual(doc.por_id["x"].texto(), "Hola")

    def test_fragmento_es_la_etiqueta_de_apertura(self):
        doc = analizar('<img src="logo.png" class="a">')
        self.assertEqual(doc.elementos("img")[0].fuente, '<img src="logo.png" class="a">')

    def test_orden_del_documento(self):
        doc = analizar("<h1>a</h1><div><h2>b</h2></div><h3>c</h3>")
        self.assertEqual([e.etiqueta for e in doc.elementos() if e.etiqueta[0] == "h"],
                         ["h1", "h2", "h3"])


class TestNombreAccesible(unittest.TestCase):
    def nombre(self, html, etiqueta):
        doc = analizar(html)
        return nombre_accesible(doc.elementos(etiqueta)[0], doc)

    def test_aria_labelledby(self):
        self.assertEqual(self.nombre("<span id='t'>Correo</span><input aria-labelledby='t'>", "input"),
                         "Correo")

    def test_aria_label(self):
        self.assertEqual(self.nombre("<input aria-label='Buscar'>", "input"), "Buscar")

    def test_label_for(self):
        self.assertEqual(self.nombre("<label for='e'>Email</label><input id='e'>", "input"), "Email")

    def test_label_envolvente(self):
        self.assertEqual(self.nombre("<label>Nombre <input></label>", "input"), "Nombre")

    def test_texto_del_enlace(self):
        self.assertEqual(self.nombre("<a href='/'>  Inicio \n </a>", "a"), "Inicio")

    def test_alt_de_imagen_interna(self):
        self.assertEqual(self.nombre("<a href='/'><img src='l.png' alt='Portada'></a>", "a"), "Portada")

    def test_title_como_ultimo_recurso(self):
        self.assertEqual(self.nombre("<input title='Teléfono'>", "input"), "Teléfono")

    def test_contenido_oculto_no_cuenta(self):
        self.assertEqual(self.nombre("<a href='/'><span aria-hidden='true'>★</span></a>", "a"), "")

    def test_sin_nombre(self):
        self.assertEqual(self.nombre("<input type='text'>", "input"), "")


if __name__ == "__main__":
    unittest.main()
