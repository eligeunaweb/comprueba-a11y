import unittest

from ayuda import avisos


class TestCampoEtiqueta(unittest.TestCase):
    def test_campo_sin_etiqueta_es_fallo(self):
        resultado = avisos("<form>\n<input type='email' name='correo'>\n</form>", "campo-etiqueta")
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0].linea, 2)
        self.assertIn("email", resultado[0].datos["campo"])

    def test_formas_validas_de_etiquetar(self):
        correctos = [
            "<label for='c'>Correo</label><input id='c' type='email'>",
            "<label>Correo <input type='email'></label>",
            "<input type='email' aria-label='Correo'>",
            "<span id='t'>Correo</span><input type='email' aria-labelledby='t'>",
            "<input type='email' title='Correo'>",
        ]
        for html in correctos:
            with self.subTest(html=html):
                self.assertEqual(avisos(html, "campo-etiqueta"), [])

    def test_tipos_que_no_necesitan_etiqueta(self):
        for tipo in ("hidden", "submit", "button", "reset", "image"):
            with self.subTest(tipo=tipo):
                self.assertEqual(avisos(f"<input type='{tipo}'>", "campo-etiqueta"), [])

    def test_select_y_textarea_sin_etiqueta(self):
        self.assertEqual(len(avisos("<select><option>A</option></select>", "campo-etiqueta")), 1)
        self.assertEqual(len(avisos("<textarea></textarea>", "campo-etiqueta")), 1)

    def test_label_vacia_no_vale(self):
        self.assertEqual(len(avisos("<label for='c'> </label><input id='c'>", "campo-etiqueta")), 1)


if __name__ == "__main__":
    unittest.main()
