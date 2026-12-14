# comprueba-a11y

Herramienta de línea de comandos que revisa páginas HTML y señala fallos básicos de accesibilidad.
Cada aviso indica la línea, el criterio WCAG 2.2 que incumple, por qué afecta a las personas y cómo
corregirlo. Mensajes en español (por defecto) e inglés.

```text
$ comprueba-a11y tienda.html
tienda.html
  6:1  error  [img-alt]  La imagen no tiene texto alternativo.
      <img src="oferta.jpg">
      WCAG 1.1.1 Contenido no textual (nivel A)
      Quien usa un lector de pantalla no sabrá qué muestra la imagen; algunos lectores leen en su lugar el nombre del archivo.
      Cómo corregirlo: Añade un atributo alt que diga lo que transmite la imagen, o alt="" si es solo decorativa.

Avisos: 1. Archivos revisados: 1.
  img-alt: 1

Esta revisión automática no sustituye una revisión manual ni las pruebas con lectores de pantalla.
```

## Qué comprueba

| Id | Gravedad | WCAG | Qué detecta |
|---|---|---|---|
| `html-lang` | error | 3.1.1 | Página sin `lang` o con un valor no válido |
| `img-alt` | error | 1.1.1 | `img`, `input type="image"` y `area` sin texto alternativo |
| `campo-etiqueta` | error | 1.3.1, 4.1.2 | Campos sin etiqueta (`label`, `aria-label`, `aria-labelledby` o `title`) |
| `enlace-vacio` | error | 2.4.4, 4.1.2 | Enlaces sin texto ni nombre accesible |
| `enlace-generico` | advertencia | 2.4.4 | Enlaces como «leer más», «aquí» o «click here» |
| `encabezado-salto` | advertencia | 1.3.1 | Saltos de nivel entre encabezados (h2 → h4) |

Las advertencias dependen del contexto: hay que revisarlas, no siempre son fallos.

## Qué no hace

- **No dice que una página sea accesible.** No hay puntuación global: que no aparezcan avisos solo
  significa que estas seis comprobaciones no han encontrado nada.
- No ejecuta JavaScript: revisa el HTML tal como está en el archivo.
- No revisa contraste, foco, CSS, vídeo ni audio, ni descarga páginas de internet.
- El cálculo del nombre accesible es una versión simplificada del algoritmo del W3C.

## Instalación

Requiere Python 3.11 o superior. No tiene dependencias.

```text
git clone https://github.com/eligeunaweb/comprueba-a11y
cd comprueba-a11y
pip install .          # o: uv tool install .
```

## Uso

```text
comprueba-a11y pagina.html                 # un archivo
comprueba-a11y sitio/                      # una carpeta, con sus subcarpetas (.html y .htm)
curl -s https://ejemplo.es | comprueba-a11y -   # entrada estándar
comprueba-a11y --formato json sitio/       # JSON para integración continua
comprueba-a11y --idioma en pagina.html     # mensajes en inglés
comprueba-a11y --desactivar enlace-generico,encabezado-salto sitio/
comprueba-a11y --listar                    # comprobaciones disponibles
```

La salida es siempre UTF-8. En Windows PowerShell 5.1, si redirige la salida a otro programa,
ejecute antes `[Console]::OutputEncoding = [Text.Encoding]::UTF8` para ver bien las tildes.

### Códigos de salida

| Código | Significado |
|---|---|
| 0 | Sin avisos |
| 1 | Hay al menos un aviso |
| 2 | Error de uso, archivo ilegible o ningún archivo HTML revisado |

El formato JSON está descrito en
[specs/001-comprobaciones-basicas/contracts/cli.md](specs/001-comprobaciones-basicas/contracts/cli.md).

## Probado con páginas reales

Con la demostración «Before and After» del W3C
([`tests/fixtures/real/`](tests/fixtures/real/LEEME.md)), la versión inaccesible da 46 avisos, todos
correctos, y la versión corregida no da ninguno.

## Cómo se ha construido: GitHub Spec Kit

Este proyecto se ha desarrollado con desarrollo guiado por especificaciones (SDD) usando
[GitHub Spec Kit](https://github.com/github/spec-kit). Cada fase deja su documento, y el historial
de git sigue ese orden:

1. [Constitución](.specify/memory/constitution.md): siete principios, entre ellos «nada que parezca
   accesibilidad sin serlo», «nunca fallar en silencio» y «pruebas primero».
2. [Especificación](specs/001-comprobaciones-basicas/spec.md): historias de usuario, requisitos y
   criterios de éxito medibles, sin decisiones técnicas.
3. [Plan](specs/001-comprobaciones-basicas/plan.md), con su
   [investigación](specs/001-comprobaciones-basicas/research.md),
   [modelo de datos](specs/001-comprobaciones-basicas/data-model.md) y
   [contrato](specs/001-comprobaciones-basicas/contracts/cli.md).
4. [Tareas](specs/001-comprobaciones-basicas/tasks.md): 33 tareas por historia de usuario.
5. Implementación con pruebas primero: en el historial, cada bloque de pruebas se guarda fallando
   antes del código que las hace pasar.

## Pruebas

```text
python -m unittest discover -s tests
```

## Licencia

MIT. Autor: Álvaro Martínez Hidalgo.
