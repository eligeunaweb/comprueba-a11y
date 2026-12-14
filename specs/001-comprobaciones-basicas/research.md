# Research: Comprobaciones básicas de accesibilidad en HTML

## 1. Analizador de HTML

- **Decision**: `html.parser.HTMLParser` de la biblioteca estándar, construyendo un árbol propio de
  elementos con la posición que da `getpos()` (línea y columna).
- **Rationale**: no añade dependencias (principio VI), tolera HTML mal formado y da la posición de
  cada etiqueta, que necesitamos para los avisos (principio IV).
- **Alternatives considered**: `lxml` y `BeautifulSoup` (más cómodos, pero son dependencias
  externas); `html5lib` (sigue la especificación al pie de la letra, pero es lento y externo).

## 2. Cierre de etiquetas mal formadas

- **Decision**: al cerrar una etiqueta, se busca hacia arriba la abierta del mismo nombre y se
  cierran las intermedias; los elementos vacíos (`img`, `input`, `br`...) no se apilan.
- **Rationale**: es suficiente para saber qué texto queda dentro de cada enlace o etiqueta y qué
  campo envuelve cada `<label>`.
- **Alternatives considered**: implementar el algoritmo completo de construcción de árbol de HTML5
  (desproporcionado para esta versión).

## 3. Nombre accesible

- **Decision**: cálculo simplificado: `aria-labelledby` (textos de los elementos referidos) →
  `aria-label` → `<label for>` o `<label>` envolvente (campos) → texto del contenido, incluido el
  `alt` de imágenes internas (enlaces) → `title`.
- **Rationale**: cubre los casos de la especificación sin implementar todo el algoritmo
  «Accessible Name and Description Computation» del W3C.
- **Alternatives considered**: el algoritmo completo (queda documentado como limitación).

## 4. Criterios WCAG

- **Decision**: WCAG 2.2, versión en español de los nombres para los mensajes en español.
- Asignación: `img-alt` → 1.1.1 (A); `campo-etiqueta` → 1.3.1 (A) y 4.1.2 (A); `enlace-vacio` →
  2.4.4 (A) y 4.1.2 (A); `enlace-generico` → 2.4.4 (A), advertencia; `encabezado-salto` → 1.3.1 (A),
  advertencia; `html-lang` → 3.1.1 (A).
- **Rationale**: los saltos de encabezado y los textos genéricos dependen del contexto, así que se
  marcan como advertencia y no como error (principio I).

## 5. Idioma válido

- **Decision**: `lang` presente, no vacío y con forma de etiqueta BCP 47 (`es`, `es-ES`, `en-GB`...).
- **Alternatives considered**: validar contra el registro de la IANA (requiere una lista grande; se
  deja para más adelante).

## 6. Codificación

- **Decision**: leer como UTF-8; si falla, buscar `<meta charset>` en los primeros bytes y reintentar;
  si sigue fallando, avisar y salir con código 2 para ese archivo.

## 7. Pruebas

- **Decision**: `unittest`, con fragmentos HTML en línea para cada caso y páginas completas en
  `tests/fixtures/`.
- **Rationale**: sin dependencias; se ejecuta con `python -m unittest`.
