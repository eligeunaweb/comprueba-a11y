# ConstituciÃ³n de comprueba-a11y

## Core Principles

### I. Comprobar el HTML real

Cada aviso MUST salir de analizar el HTML tal como se recibe, nunca de suponer cÃ³mo deberÃ­a
generarse. Cuando un aspecto no se puede comprobar de forma automÃ¡tica (por ejemplo, si un
texto alternativo describe bien la imagen), la herramienta MUST decirlo de forma explÃ­cita en
lugar de darlo por bueno.

RazÃ³n: los informes de accesibilidad que aciertan sobre el papel pero no sobre la pÃ¡gina real
hacen daÃ±o a las personas que dependen de ella.

### II. Nada que parezca accesibilidad sin serlo

La herramienta MUST NOT emitir puntuaciones globales, sellos ni frases del tipo Â«pÃ¡gina
accesibleÂ» o Â«100 % accesibleÂ». Solo informa de fallos concretos detectados. Toda salida MUST
recordar que no sustituye una revisiÃ³n manual ni las pruebas con lectores de pantalla reales.

RazÃ³n: el sector rechaza con razÃ³n las herramientas que prometen accesibilidad automÃ¡tica.

### III. Nunca fallar en silencio

Si un archivo no existe, no se puede leer o su contenido no se puede analizar, la herramienta
MUST mostrar un mensaje claro y terminar con un cÃ³digo de salida distinto de cero. Una
ejecuciÃ³n sin avisos MUST distinguirse de una ejecuciÃ³n que no ha podido comprobar nada.

### IV. Cada aviso cita su criterio WCAG

Cada aviso MUST incluir: el identificador de la comprobaciÃ³n, el criterio WCAG 2.2 relacionado
(nÃºmero y nombre), el nivel (A, AA), la lÃ­nea del HTML donde aparece y una explicaciÃ³n en
lenguaje llano de por quÃ© afecta a las personas y cÃ³mo corregirlo.

### V. Pruebas primero (NO NEGOCIABLE)

Cada comprobaciÃ³n MUST tener pruebas automÃ¡ticas con fragmentos de HTML que la cumplen y que la
incumplen, escritas antes que el cÃ³digo de la comprobaciÃ³n. Ninguna comprobaciÃ³n se da por
terminada si sus pruebas no fallan primero y pasan despuÃ©s.

### VI. Sencilla y sin dependencias innecesarias

El nÃºcleo MUST funcionar solo con la biblioteca estÃ¡ndar de Python (3.11 o superior). Se usa
desde la lÃ­nea de comandos y ofrece dos salidas: texto legible para personas y JSON estable para
otros programas. Cualquier dependencia externa MUST justificarse por escrito en el plan.

### VII. Mensajes en espaÃ±ol, con inglÃ©s disponible

Los mensajes al usuario MUST estar en espaÃ±ol por defecto y MUST poder mostrarse en inglÃ©s con
una opciÃ³n. Los textos MUST estar separados del cÃ³digo de las comprobaciones, de modo que ninguna
persona usuaria vea nunca una clave interna en lugar del texto.

## Restricciones tÃ©cnicas

- Python 3.11 o superior; empaquetado con `pyproject.toml` e instalable con `uv` o `pip`.
- Analizador de HTML de la biblioteca estÃ¡ndar (`html.parser`), tolerante con HTML mal formado.
- Sin acceso a la red: la herramienta analiza archivos locales o la entrada estÃ¡ndar.
- CÃ³digos de salida documentados: 0 sin avisos, 1 con avisos, 2 error de uso o de lectura.
- Licencia libre (MIT).

## Flujo de trabajo y calidad

- Todo cambio de comportamiento empieza por una especificaciÃ³n en `specs/` (Spec Kit) antes del
  cÃ³digo.
- Las pruebas (`unittest` o `pytest`) MUST pasar antes de cada commit.
- Cada comprobaciÃ³n nueva se valida ademÃ¡s contra al menos una pÃ¡gina HTML real guardada en
  `tests/fixtures/`.
- Los commits describen el cambio en espaÃ±ol.

## Governance

Esta constituciÃ³n prevalece sobre cualquier otra prÃ¡ctica del proyecto. Las especificaciones,
planes y tareas generados con Spec Kit MUST comprobar que la cumplen. Las enmiendas se hacen con
`/speckit-constitution`, se registran en el informe de impacto y siguen versionado semÃ¡ntico:
MAJOR al eliminar o redefinir un principio, MINOR al aÃ±adir uno o ampliar una secciÃ³n, PATCH para
aclaraciones de redacciÃ³n.

**Version**: 1.0.0 | **Ratified**: 2026-12-14 | **Last Amended**: 2026-12-14
