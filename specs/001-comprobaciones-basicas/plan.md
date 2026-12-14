# Implementation Plan: Comprobaciones básicas de accesibilidad en HTML

**Branch**: `001-comprobaciones-basicas` | **Date**: 2026-12-14 | **Spec**: [spec.md](./spec.md)

**Note**: This template is filled in by the `/speckit-plan` command; its definition describes the execution workflow.

## Summary

Herramienta de línea de comandos en Python que lee HTML (archivos, carpetas o entrada estándar),
construye un árbol ligero de elementos con su línea y columna, y le pasa seis comprobaciones
independientes (imágenes, campos, enlaces vacíos, enlaces genéricos, encabezados e idioma). Los
avisos se presentan en texto (español o inglés) o en JSON, con códigos de salida 0/1/2. Solo usa
la biblioteca estándar.

## Technical Context

**Language/Version**: Python 3.11+

**Primary Dependencies**: ninguna fuera de la biblioteca estándar (`html.parser`, `argparse`,
`json`, `pathlib`, `unittest`)

**Storage**: N/A (lee archivos locales; los textos de los mensajes van en JSON dentro del paquete)

**Testing**: `unittest` de la biblioteca estándar (compatible con `pytest` si está instalado)

**Target Platform**: Windows, macOS y Linux con Python 3.11+

**Project Type**: cli + biblioteca (las comprobaciones se pueden importar desde otro programa)

**Performance Goals**: página de 5.000 líneas en menos de 2 s (SC-003); un solo recorrido del HTML

**Constraints**: sin red, sin ejecutar JavaScript, tolerante con HTML mal formado

**Scale/Scope**: seis comprobaciones, dos idiomas, tres formas de entrada

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principio | Cómo lo cumple el plan | Estado |
|---|---|---|
| I. Comprobar el HTML real | Se analiza el HTML recibido; las advertencias que requieren juicio humano (texto genérico, saltos de encabezado) se marcan como «advertencia», no como «error». | Cumple |
| II. Nada que parezca accesibilidad sin serlo | Sin puntuación global; el informe de texto siempre termina con el recordatorio (FR-012, FR-013). | Cumple |
| III. Nunca fallar en silencio | Código 2 y mensaje para archivo ilegible, carpeta sin HTML o entrada vacía. | Cumple |
| IV. Cada aviso cita su criterio WCAG | La entidad Comprobación lleva criterio, nombre y nivel; el Aviso no se puede crear sin ella. | Cumple |
| V. Pruebas primero | `tasks.md` ordena las pruebas antes de cada comprobación. | Cumple |
| VI. Sencilla y sin dependencias | Solo biblioteca estándar; salida texto y JSON. | Cumple |
| VII. Español con inglés | Textos en `textos/es.json` y `textos/en.json`; una prueba verifica que ambos tienen las mismas claves y que no se muestra nunca una clave. | Cumple |

Re-check tras la fase 1: sin cambios, todo cumple. No hay violaciones que justificar.

## Project Structure

### Documentation (this feature)

```text
specs/001-comprobaciones-basicas/
├── plan.md              # Este archivo
├── research.md          # Fase 0
├── data-model.md        # Fase 1
├── quickstart.md        # Fase 1
├── contracts/
│   └── cli.md           # Contrato de la línea de comandos y del JSON
└── tasks.md             # Fase 2 (/speckit-tasks)
```

### Source Code (repository root)

```text
pyproject.toml
src/comprueba_a11y/
├── __init__.py
├── __main__.py          # python -m comprueba_a11y
├── cli.py               # argumentos, entradas, códigos de salida
├── documento.py         # lectura del HTML y árbol de elementos con línea/columna
├── modelo.py            # Comprobacion, Aviso, Informe
├── nombre_accesible.py  # cálculo simplificado del nombre accesible
├── informe_texto.py     # salida legible
├── informe_json.py      # salida JSON
├── textos.py            # carga de mensajes por idioma
├── textos/
│   ├── es.json
│   └── en.json
└── comprobaciones/
    ├── __init__.py      # registro de comprobaciones
    ├── imagenes.py      # img-alt
    ├── campos.py        # campo-etiqueta
    ├── enlaces.py       # enlace-vacio, enlace-generico
    ├── encabezados.py   # encabezado-salto
    └── idioma.py        # html-lang

tests/
├── fixtures/            # páginas HTML de ejemplo (correctas, con fallos, reales)
├── test_documento.py
├── test_imagenes.py
├── test_campos.py
├── test_enlaces.py
├── test_encabezados.py
├── test_idioma.py
├── test_textos.py
└── test_cli.py
```

**Structure Decision**: un único proyecto con estructura `src/`, una comprobación por módulo para
que cada una se pruebe y se desactive por separado (FR-014).

## Complexity Tracking

Sin violaciones de la constitución: sección vacía.
