# Feature Specification: Comprobaciones básicas de accesibilidad en HTML

**Feature Branch**: `001-comprobaciones-basicas`

**Created**: 2026-12-14

**Status**: Draft

**Input**: User description: "Herramienta de línea de comandos que revise una o varias páginas HTML y
señale fallos básicos de accesibilidad: imágenes sin texto alternativo, campos de formulario sin
etiqueta, enlaces vacíos o con texto genérico, encabezados que se saltan niveles y falta de idioma en
la página. Mensajes en español, con opción de inglés y salida JSON."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Revisar una página y ver sus fallos (Priority: P1)

Una persona que desarrolla o mantiene webs (por ejemplo, en una agencia de WordPress) guarda una
página en HTML y la revisa con la herramienta. Recibe una lista de fallos concretos, cada uno con la
línea donde está, el criterio WCAG que incumple y cómo corregirlo, en español.

**Why this priority**: es el uso principal. Sin esto la herramienta no aporta nada.

**Independent Test**: se puede probar con un archivo HTML que contenga una imagen sin `alt` y
comprobar que aparece un aviso con su línea, el criterio 1.1.1 y una explicación.

**Acceptance Scenarios**:

1. **Given** un archivo HTML con una imagen sin texto alternativo en la línea 12, **When** la persona
   lo revisa, **Then** ve un aviso que indica la línea 12, el criterio «1.1.1 Contenido no textual
   (A)» y cómo corregirlo.
2. **Given** un archivo HTML sin ninguno de los fallos que la herramienta sabe detectar, **When** la
   persona lo revisa, **Then** ve que no se han encontrado fallos de las comprobaciones realizadas y
   un recordatorio de que eso no significa que la página sea accesible.
3. **Given** un archivo con varios fallos de distinto tipo, **When** la persona lo revisa, **Then**
   ve todos los fallos ordenados por línea y un recuento por tipo.

---

### User Story 2 - Usarla en procesos automáticos (Priority: P2)

Una persona quiere integrar la revisión en un proceso automático (por ejemplo, antes de publicar una
web). Pide la salida en JSON y usa el código de salida para saber si hay fallos.

**Why this priority**: permite usarla en integración continua y en otras herramientas, pero
requiere que la P1 exista.

**Independent Test**: revisar un archivo con fallos pidiendo JSON y comprobar que la salida es JSON
válido con un elemento por fallo y que el código de salida es 1.

**Acceptance Scenarios**:

1. **Given** un archivo con fallos, **When** se pide la salida en JSON, **Then** se obtiene JSON
   válido con, para cada fallo: identificador de la comprobación, criterio WCAG, nivel, archivo,
   línea, columna y mensaje.
2. **Given** un archivo sin fallos detectados, **When** se revisa, **Then** el código de salida es 0.
3. **Given** un archivo con fallos, **When** se revisa, **Then** el código de salida es 1.

---

### User Story 3 - Revisar varias páginas a la vez y elegir idioma (Priority: P3)

Una persona revisa todas las páginas HTML de una carpeta de una vez y, si trabaja con un equipo
internacional, pide los mensajes en inglés.

**Why this priority**: ahorra tiempo en webs con muchas páginas, pero cada página ya se puede revisar
una a una con la P1.

**Independent Test**: revisar una carpeta con tres archivos HTML y comprobar que salen los fallos de
los tres, agrupados por archivo; repetir con la opción de inglés y comprobar que todos los mensajes
salen en inglés.

**Acceptance Scenarios**:

1. **Given** una carpeta con varios archivos `.html` y `.htm`, **When** se revisa la carpeta,
   **Then** se revisan todos (también los de subcarpetas) y los fallos salen agrupados por archivo.
2. **Given** la opción de idioma inglés, **When** se revisa un archivo con fallos, **Then** todos los
   mensajes y explicaciones salen en inglés, sin ninguna clave interna visible.

---

### Edge Cases

- El archivo indicado no existe o no se puede leer: mensaje claro y código de salida 2.
- La carpeta indicada no contiene ningún archivo HTML: se avisa de que no se ha revisado nada y el
  código de salida es 2, para no confundirlo con «sin fallos».
- HTML mal formado (etiquetas sin cerrar, atributos rotos): se revisa lo que se pueda y no se
  interrumpe la ejecución.
- Archivo con una codificación distinta de UTF-8: se intenta leer con la codificación declarada en
  la página; si no es posible, se avisa.
- Imagen con `alt=""`: se considera decorativa y correcta, no es un fallo.
- Imagen con `role="presentation"` o `aria-hidden="true"`: no se exige texto alternativo.
- Campo con etiqueta proporcionada por `aria-label` o `aria-labelledby`: se considera etiquetado.
- Enlace con imagen dentro: su nombre es el texto alternativo de la imagen.
- Campos ocultos (`type="hidden"`) y botones: no necesitan etiqueta.
- Página sin ningún encabezado: no es un salto de nivel; no se avisa por esa comprobación.
- Fragmento de HTML sin elemento `<html>`: no se avisa de falta de idioma.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: La herramienta MUST aceptar uno o varios archivos HTML, una o varias carpetas, o HTML
  por la entrada estándar.
- **FR-002**: MUST detectar imágenes (`<img>`, `<input type="image">`, `<area>`) sin texto
  alternativo y asociarlas al criterio 1.1.1 (A).
- **FR-003**: MUST detectar campos de formulario sin nombre accesible (sin `<label>` asociada, ni
  envolvente, ni `aria-label`, ni `aria-labelledby`, ni `title`) y asociarlos al criterio 1.3.1 (A) y
  4.1.2 (A).
- **FR-004**: MUST detectar enlaces sin nombre accesible y asociarlos al criterio 2.4.4 (A) y 4.1.2
  (A).
- **FR-005**: MUST detectar enlaces cuyo texto sea genérico («pincha aquí», «haz clic aquí», «leer
  más», «más información», «aquí», «click here», «read more», «more», «here») y asociarlos al
  criterio 2.4.4 (A), indicando que es una advertencia que una persona debe revisar en contexto.
- **FR-006**: MUST detectar saltos de nivel en los encabezados (por ejemplo, de `h2` a `h4`) y
  asociarlos al criterio 1.3.1 (A).
- **FR-007**: MUST detectar la falta de atributo `lang` válido en el elemento `<html>` y asociarlo al
  criterio 3.1.1 (A).
- **FR-008**: Cada aviso MUST incluir: identificador de la comprobación, criterio WCAG (número y
  nombre), nivel, gravedad (error o advertencia), archivo, línea, columna, un fragmento del HTML
  afectado y una explicación de cómo corregirlo.
- **FR-009**: MUST ofrecer salida en texto legible (por defecto) y en JSON.
- **FR-010**: MUST mostrar los mensajes en español por defecto y en inglés si se pide.
- **FR-011**: MUST terminar con código 0 si no hay avisos, 1 si hay avisos y 2 si hay un error de
  uso o de lectura.
- **FR-012**: Toda salida en texto MUST incluir el recordatorio de que la revisión automática no
  sustituye la revisión manual ni las pruebas con lectores de pantalla.
- **FR-013**: MUST NOT emitir ninguna puntuación global ni declarar una página como accesible.
- **FR-014**: MUST permitir desactivar comprobaciones concretas por su identificador.

### Key Entities

- **Comprobación**: una regla concreta (identificador, criterio WCAG, nivel, gravedad, textos en
  español e inglés).
- **Aviso**: un fallo encontrado por una comprobación en un archivo (comprobación, archivo, línea,
  columna, fragmento).
- **Informe**: el conjunto de avisos de una ejecución, agrupado por archivo, con recuentos por
  comprobación y la lista de archivos revisados.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: En un conjunto de páginas de prueba con fallos conocidos, la herramienta detecta el
  100 % de los fallos de los seis tipos especificados.
- **SC-002**: En las páginas de prueba correctas (incluidos los casos límite: `alt=""`,
  `aria-label`, campos ocultos), la herramienta no produce ningún aviso falso.
- **SC-003**: Una página de 5.000 líneas se revisa en menos de 2 segundos en un portátil normal.
- **SC-004**: Una persona que no conoce WCAG entiende qué corregir en cada aviso sin consultar
  documentación externa (comprobado leyendo cada mensaje con alguien ajeno al proyecto).
- **SC-005**: El 100 % de los mensajes existen en español e inglés; ninguna ejecución muestra una
  clave interna en lugar de un texto.

## Assumptions

- Las personas usuarias son desarrolladoras o técnicas que trabajan con la línea de comandos.
- La herramienta analiza el HTML tal como se entrega, sin ejecutar JavaScript; el contenido que se
  genera en el navegador queda fuera del alcance de esta versión, y así se documenta.
- No descarga páginas de Internet: la persona guarda antes el HTML (por ejemplo, con «Guardar como»
  o `curl`). Revisar URL directamente queda para una versión posterior.
- Contraste de colores, orden de foco, vídeos y CSS quedan fuera del alcance de esta versión.
- Los textos genéricos de enlace se limitan a una lista cerrada en español e inglés, ampliable más
  adelante.
