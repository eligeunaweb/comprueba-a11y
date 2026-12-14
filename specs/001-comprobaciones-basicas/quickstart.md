# Quickstart: validar la funcionalidad de punta a punta

## Requisitos

- Python 3.11 o superior.
- Desde la raíz del repositorio: `uv pip install -e .` o `pip install -e .`

## Pruebas automáticas

```text
python -m unittest discover -s tests -v
```

Resultado esperado: todas las pruebas pasan.

## Escenarios manuales

1. **Página con fallos** (historia 1):
   `comprueba-a11y tests/fixtures/con_fallos.html`
   Esperado: un aviso por cada uno de los seis tipos, con línea y criterio WCAG; código de salida 1.
2. **Página correcta** (historia 1):
   `comprueba-a11y tests/fixtures/correcta.html`
   Esperado: «No se han encontrado fallos en las comprobaciones realizadas» y el recordatorio;
   código 0.
3. **JSON** (historia 2):
   `comprueba-a11y --formato json tests/fixtures/con_fallos.html`
   Esperado: JSON válido según [contracts/cli.md](./contracts/cli.md).
4. **Carpeta e inglés** (historia 3):
   `comprueba-a11y --idioma en tests/fixtures`
   Esperado: avisos agrupados por archivo, todos los textos en inglés.
5. **Errores** (casos límite):
   `comprueba-a11y no_existe.html` → mensaje claro, código 2.
   `comprueba-a11y carpeta_vacia/` → «No se ha revisado ningún archivo HTML», código 2.
6. **Rendimiento** (SC-003): `tests/test_real.py` genera una página de 5.000 líneas y comprueba que se revisa en menos de 2 s.
