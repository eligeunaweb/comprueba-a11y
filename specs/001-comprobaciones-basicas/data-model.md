# Data Model: Comprobaciones básicas de accesibilidad en HTML

## Elemento

Nodo del árbol construido a partir del HTML.

| Campo | Tipo | Notas |
|---|---|---|
| etiqueta | texto en minúsculas | `img`, `a`, `input`... |
| atributos | diccionario | nombres en minúsculas; valor `""` si el atributo no lleva valor |
| linea, columna | enteros | posición de la etiqueta de apertura (línea desde 1, columna desde 1) |
| hijos | lista de Elemento o texto | en orden |
| padre | Elemento o nada | |

## Documento

| Campo | Tipo | Notas |
|---|---|---|
| ruta | texto | ruta del archivo o `<stdin>` |
| raiz | Elemento | raíz sintética que contiene todo |
| por_id | diccionario id → Elemento | para `aria-labelledby` y `<label for>` |
| lineas | lista de texto | para extraer el fragmento de cada aviso |

## Comprobacion

| Campo | Tipo | Notas |
|---|---|---|
| id | texto | `img-alt`, `campo-etiqueta`, `enlace-vacio`, `enlace-generico`, `encabezado-salto`, `html-lang` |
| criterios | lista de (número, nivel) | por ejemplo `[("1.1.1", "A")]` |
| gravedad | `error` o `advertencia` | |
| revisar | función Documento → lista de Aviso | |

Reglas: el `id` es único; cada `id` MUST tener título, explicación y corrección en todos los
idiomas (principio VII).

## Aviso

| Campo | Tipo | Notas |
|---|---|---|
| comprobacion | id de Comprobacion | |
| archivo | texto | |
| linea, columna | enteros | |
| fragmento | texto | la etiqueta afectada, recortada a 120 caracteres |
| datos | diccionario | valores para el mensaje (por ejemplo, `{"desde": 2, "hasta": 4}`) |

## Informe

| Campo | Tipo | Notas |
|---|---|---|
| archivos_revisados | lista de texto | |
| avisos | lista de Aviso | ordenados por archivo y línea |
| errores_lectura | lista de (archivo, motivo) | archivos que no se pudieron revisar |

Derivados: recuento por comprobación; código de salida = 2 si hay errores de lectura o no se ha
revisado ningún archivo, 1 si hay avisos, 0 en otro caso.
