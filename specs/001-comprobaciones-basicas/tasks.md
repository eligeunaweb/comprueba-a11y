---

description: "Lista de tareas de la funcionalidad 001"
---

# Tasks: Comprobaciones básicas de accesibilidad en HTML

**Input**: Design documents from `/specs/001-comprobaciones-basicas/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/cli.md, quickstart.md

**Tests**: incluidas y obligatorias. La constitución (principio V, no negociable) exige escribir las
pruebas antes del código y verlas fallar.

**Organization**: tareas agrupadas por historia de usuario.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: se puede hacer en paralelo (archivos distintos, sin dependencias)
- **[Story]**: historia de usuario (US1, US2, US3)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: estructura del proyecto

- [ ] T001 Crear la estructura `src/comprueba_a11y/`, `src/comprueba_a11y/comprobaciones/`, `src/comprueba_a11y/textos/` y `tests/fixtures/` según plan.md
- [ ] T002 Crear `pyproject.toml` (Python ≥ 3.11, sin dependencias, script `comprueba-a11y = comprueba_a11y.cli:main`, licencia MIT) y `LICENSE`
- [ ] T003 [P] Crear `.gitignore` de Python y `README.md` mínimo

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: lectura del HTML, modelo y textos, que necesitan todas las historias

- [ ] T004 [P] Pruebas del árbol en `tests/test_documento.py`: líneas y columnas, elementos vacíos (`img`, `input`, `br`), etiquetas sin cerrar, atributos sin valor, índice `por_id` (data-model.md `Documento.por_id`, `Elemento.linea`, `Elemento.columna`)
- [ ] T005 Implementar `src/comprueba_a11y/documento.py`: lectura UTF-8 con reintento por `<meta charset>` (research.md §6) y construcción del árbol con `html.parser` (research.md §1–2) hasta que T004 pase
- [ ] T006 [P] Implementar `src/comprueba_a11y/modelo.py` con `Comprobacion` (`id` único, `criterios`, `gravedad`), `Aviso` (`fragmento` recortado a 120 caracteres) e `Informe` con su código de salida derivado (data-model.md `Informe`)
- [ ] T007 [P] Pruebas de textos en `tests/test_textos.py`: `es.json` y `en.json` tienen exactamente las mismas claves; cada comprobación registrada tiene título, explicación y corrección; pedir una clave inexistente lanza un error en vez de devolver la clave (principio VII)
- [ ] T008 Implementar `src/comprueba_a11y/textos.py` y los archivos `textos/es.json` y `textos/en.json` hasta que T007 pase
- [ ] T009 [P] Pruebas del nombre accesible en `tests/test_documento.py` (aria-labelledby, aria-label, label for, label envolvente, texto, alt de imagen interna, title)
- [ ] T010 Implementar `src/comprueba_a11y/nombre_accesible.py` (research.md §3) hasta que T009 pase
- [ ] T011 Crear el registro de comprobaciones en `src/comprueba_a11y/comprobaciones/__init__.py`

**Checkpoint**: el HTML se lee y se recorre; las comprobaciones ya se pueden escribir

---

## Phase 3: User Story 1 - Revisar una página y ver sus fallos (Priority: P1) 🎯 MVP

**Goal**: revisar un archivo y ver cada fallo con línea, criterio WCAG y corrección, en español

**Independent Test**: `comprueba-a11y tests/fixtures/con_fallos.html` muestra un aviso de cada tipo y sale con 1

### Tests for User Story 1 ⚠️

> Escribir primero y comprobar que fallan

- [ ] T012 [P] [US1] Pruebas de `img-alt` en `tests/test_imagenes.py`: `img` sin alt (fallo), `alt=""` (correcto), `role="presentation"` y `aria-hidden="true"` (correcto), `input type="image"` y `area` sin alt (fallo)
- [ ] T013 [P] [US1] Pruebas de `campo-etiqueta` en `tests/test_campos.py`: campo sin etiqueta (fallo); `label for`, label envolvente, `aria-label`, `aria-labelledby`, `title` (correcto); `type="hidden"`, `submit`, `button`, `reset`, `image` (no aplica); `select` y `textarea` sin etiqueta (fallo)
- [ ] T014 [P] [US1] Pruebas de `enlace-vacio` y `enlace-generico` en `tests/test_enlaces.py`: enlace sin texto ni nombre (fallo), enlace con imagen con alt (correcto), enlace con imagen sin alt (fallo), cada texto genérico de FR-005 en español e inglés sin distinguir mayúsculas ni espacios (advertencia), «Leer más sobre la devolución» (correcto), `<a>` sin `href` (no aplica)
- [ ] T015 [P] [US1] Pruebas de `encabezado-salto` en `tests/test_encabezados.py`: h1→h2→h3 (correcto), h2→h4 (advertencia con desde/hasta), bajar de nivel h4→h2 (correcto), sin encabezados (correcto)
- [ ] T016 [P] [US1] Pruebas de `html-lang` en `tests/test_idioma.py`: sin `lang` (fallo), `lang=""` (fallo), `lang="es"` y `lang="es-ES"` (correcto), `lang="español"` (fallo), fragmento sin `<html>` (no aplica)
- [ ] T017 [P] [US1] Crear `tests/fixtures/con_fallos.html` (un fallo de cada tipo en líneas conocidas) y `tests/fixtures/correcta.html` (incluye todos los casos límite correctos de la especificación)

### Implementation for User Story 1

- [ ] T018 [P] [US1] Implementar `src/comprueba_a11y/comprobaciones/imagenes.py` hasta que T012 pase
- [ ] T019 [P] [US1] Implementar `src/comprueba_a11y/comprobaciones/campos.py` hasta que T013 pase
- [ ] T020 [P] [US1] Implementar `src/comprueba_a11y/comprobaciones/enlaces.py` hasta que T014 pase
- [ ] T021 [P] [US1] Implementar `src/comprueba_a11y/comprobaciones/encabezados.py` hasta que T015 pase
- [ ] T022 [P] [US1] Implementar `src/comprueba_a11y/comprobaciones/idioma.py` hasta que T016 pase
- [ ] T023 [US1] Implementar `src/comprueba_a11y/informe_texto.py`: avisos por línea, recuento por tipo, mensaje de «sin fallos en las comprobaciones realizadas» y recordatorio final siempre (FR-012, FR-013)
- [ ] T024 [US1] Pruebas de punta a punta de un archivo en `tests/test_cli.py` (códigos 0, 1 y 2 para archivo inexistente) y `src/comprueba_a11y/cli.py` + `__main__.py` con entrada de un archivo

**Checkpoint**: la historia 1 funciona sola (MVP)

---

## Phase 4: User Story 2 - Usarla en procesos automáticos (Priority: P2)

**Goal**: salida JSON estable y códigos de salida fiables

**Independent Test**: `comprueba-a11y --formato json tests/fixtures/con_fallos.html` devuelve JSON válido según contracts/cli.md y sale con 1

- [ ] T025 [P] [US2] Pruebas en `tests/test_cli.py`: el JSON se puede leer, tiene las claves del contrato, las claves no cambian con `--idioma en`, recuento correcto
- [ ] T026 [US2] Implementar `src/comprueba_a11y/informe_json.py` y la opción `--formato` en `cli.py` hasta que T025 pase
- [ ] T027 [US2] Entrada estándar (`-`) en `cli.py` con su prueba; entrada vacía → código 2

**Checkpoint**: historias 1 y 2 funcionan por separado

---

## Phase 5: User Story 3 - Varias páginas e idioma (Priority: P3)

**Goal**: revisar carpetas, elegir idioma y desactivar comprobaciones

**Independent Test**: `comprueba-a11y --idioma en tests/fixtures` revisa todos los archivos, agrupa por archivo y todo sale en inglés

- [ ] T028 [P] [US3] Pruebas en `tests/test_cli.py`: carpeta con subcarpetas (`.html` y `.htm`), carpeta sin HTML → código 2, `--idioma en` sin ninguna clave visible, `--desactivar img-alt`, id desconocido → código 2, `--listar`
- [ ] T029 [US3] Implementar recorrido de carpetas, `--idioma`, `--desactivar` y `--listar` en `cli.py` hasta que T028 pase

**Checkpoint**: las tres historias funcionan

---

## Phase 6: Polish & Cross-Cutting Concerns

- [ ] T030 [P] Guardar al menos una página real en `tests/fixtures/real/` y revisarla (flujo de trabajo de la constitución); anotar en el README los avisos y si son correctos
- [ ] T031 [P] Generar `tests/fixtures/grande.html` (5.000 líneas) y una prueba de rendimiento < 2 s (SC-003)
- [ ] T032 [P] README completo en español: qué hace, qué no hace (sin JavaScript, sin contraste, sin URL), instalación, uso, códigos de salida, cómo se construyó con Spec Kit
- [ ] T033 Ejecutar todas las validaciones de quickstart.md y marcar las tareas completadas

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: sin dependencias
- **Foundational (Phase 2)**: depende de Setup; bloquea todas las historias
- **US1 (Phase 3)**: depende de Foundational
- **US2 (Phase 4)**: depende de Foundational y usa `cli.py` de US1 (T024)
- **US3 (Phase 5)**: depende de Foundational y usa `cli.py` de US1 (T024)
- **Polish (Phase 6)**: al final

### Within Each User Story

- Las pruebas se escriben y fallan antes del código (principio V)
- Comprobaciones antes del informe; informe antes de la línea de comandos

### Parallel Opportunities

- T004, T006, T007 y T009 en paralelo
- Las cinco pruebas de comprobaciones (T012–T016) en paralelo, y después las cinco implementaciones (T018–T022)
- US2 y US3 en paralelo una vez terminada T024

## Parallel Example: User Story 1

```text
Task: "Pruebas de img-alt en tests/test_imagenes.py"
Task: "Pruebas de campo-etiqueta en tests/test_campos.py"
Task: "Pruebas de enlaces en tests/test_enlaces.py"
Task: "Pruebas de encabezados en tests/test_encabezados.py"
Task: "Pruebas de idioma en tests/test_idioma.py"
```

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Fases 1 y 2
2. Fase 3 (US1)
3. **Parar y validar** con `con_fallos.html` y `correcta.html`

### Incremental Delivery

1. Setup + Foundational
2. US1 → validar (MVP)
3. US2 → validar
4. US3 → validar
5. Polish

## Notes

- Un commit por tarea o grupo lógico, en español
- Las pruebas pasan antes de cada commit (constitución, flujo de trabajo)
