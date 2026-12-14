# Contrato: línea de comandos y salida JSON

## Uso

```text
comprueba-a11y [OPCIONES] RUTA [RUTA ...]
comprueba-a11y [OPCIONES] -          # lee HTML de la entrada estándar
python -m comprueba_a11y ...         # equivalente
```

| Opción | Valores | Por defecto | Efecto |
|---|---|---|---|
| `--formato` | `texto`, `json` | `texto` | Formato de salida |
| `--idioma` | `es`, `en` | `es` | Idioma de los mensajes |
| `--desactivar` | ids separados por comas | (ninguno) | Omite esas comprobaciones (FR-014) |
| `--listar` | | | Muestra las comprobaciones disponibles y sale con 0 |
| `--version` | | | Muestra la versión y sale con 0 |

Una RUTA puede ser un archivo o una carpeta; en carpetas se revisan `*.html` y `*.htm` de forma
recursiva.

## Códigos de salida

| Código | Significado |
|---|---|
| 0 | Se revisó al menos un archivo y no hay avisos |
| 1 | Hay al menos un aviso |
| 2 | Error de uso, archivo ilegible, id de comprobación desconocido o ningún archivo revisado |

## Salida JSON (`--formato json`)

```json
{
  "version": "0.1.0",
  "idioma": "es",
  "archivos_revisados": ["tienda/index.html"],
  "errores_lectura": [{"archivo": "roto.html", "motivo": "..."}],
  "avisos": [
    {
      "comprobacion": "img-alt",
      "gravedad": "error",
      "criterios": [{"numero": "1.1.1", "nombre": "Contenido no textual", "nivel": "A"}],
      "archivo": "tienda/index.html",
      "linea": 12,
      "columna": 5,
      "fragmento": "<img src=\"logo.png\">",
      "mensaje": "La imagen no tiene texto alternativo.",
      "explicacion": "Quien usa un lector de pantalla no sabrá qué muestra la imagen; ...",
      "correccion": "Añade alt con lo que transmite la imagen, o alt=\"\" si es decorativa."
    }
  ],
  "recuento": {"img-alt": 1},
  "aviso_legal": "Esta revisión automática no sustituye una revisión manual ni las pruebas con lectores de pantalla."
}
```

Las claves del JSON son estables y no cambian con el idioma; solo cambian los textos de `nombre`,
`mensaje`, `correccion` y `aviso_legal`.
