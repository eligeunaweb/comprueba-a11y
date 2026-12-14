import json
import unittest
from importlib.resources import files

from comprueba_a11y import textos
from comprueba_a11y.comprobaciones import REGISTRO


def cargar(idioma):
    return json.loads(files("comprueba_a11y").joinpath("textos", f"{idioma}.json").read_text("utf-8"))


class TestTextos(unittest.TestCase):
    def test_los_dos_idiomas_tienen_las_mismas_claves(self):
        self.assertEqual(set(cargar("es")), set(cargar("en")))

    def test_cada_comprobacion_tiene_sus_textos(self):
        for idioma in textos.IDIOMAS:
            datos = cargar(idioma)
            for id_ in REGISTRO:
                for parte in ("titulo", "explicacion", "correccion", "resumen"):
                    with self.subTest(idioma=idioma, id=id_, parte=parte):
                        self.assertIn(f"comprobacion.{id_}.{parte}", datos)

    def test_cada_criterio_tiene_nombre(self):
        for idioma in textos.IDIOMAS:
            datos = cargar(idioma)
            for comprobacion in REGISTRO.values():
                for numero, _nivel in comprobacion.criterios:
                    with self.subTest(idioma=idioma, criterio=numero):
                        self.assertIn(f"wcag.{numero}", datos)

    def test_clave_inexistente_es_un_error(self):
        with self.assertRaises(textos.ClaveDesconocida):
            textos.t("es", "no.existe")

    def test_sustitucion_de_datos(self):
        self.assertIn("h4", textos.t("es", "comprobacion.encabezado-salto.titulo",
                                     desde=2, hasta=4, siguiente=3))

    def test_ningun_texto_vacio(self):
        for idioma in textos.IDIOMAS:
            for clave, valor in cargar(idioma).items():
                with self.subTest(idioma=idioma, clave=clave):
                    self.assertTrue(valor.strip())


if __name__ == "__main__":
    unittest.main()
