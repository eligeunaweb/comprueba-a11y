# Páginas reales

Copias de la demostración «Before and After» (BAD) de la Iniciativa de Accesibilidad Web del W3C,
descargadas el 14 de diciembre de 2026:

- `w3c-bad-antes.html`: https://www.w3.org/WAI/demos/bad/before/home.html (inaccesible a propósito)
- `w3c-bad-despues.html`: https://www.w3.org/WAI/demos/bad/after/home.html (versión corregida)

Copyright © W3C (MIT, ERCIM, Keio, Beihang). Se usan solo como datos de prueba, bajo la
[W3C Software and Document License](https://www.w3.org/copyright/software-license/).

## Resultado revisado a mano

- **Antes**: 46 avisos. 33 imágenes sin `alt` (bordes, separadores, botones de navegación y
  anuncios), 1 `select` sin etiqueta, 7 enlaces vacíos (menú de imágenes sin `alt` y flechas con
  `alt=""`), 4 enlaces genéricos («Click here», «Read More...») y la página sin `lang`. Todos son
  fallos reales.
- **Después**: ningún aviso.
- Lo que la herramienta **no** detecta en «antes» y sí documenta el W3C: contraste, tablas de
  maquetación, texto en imágenes, animaciones o la ausencia de encabezados. Quedan fuera del
  alcance de esta versión (ver la especificación).
