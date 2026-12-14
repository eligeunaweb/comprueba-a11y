"""Entidades del modelo de datos (ver data-model.md)."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from typing import Callable

LARGO_FRAGMENTO = 120


@dataclass(frozen=True)
class Comprobacion:
    id: str
    criterios: tuple[tuple[str, str], ...]  # (número WCAG, nivel)
    gravedad: str  # "error" o "advertencia"
    revisar: Callable

    def __post_init__(self):
        if self.gravedad not in ("error", "advertencia"):
            raise ValueError(f"gravedad no válida: {self.gravedad}")
        if not self.criterios:
            raise ValueError(f"{self.id}: toda comprobación cita al menos un criterio WCAG")


@dataclass
class Aviso:
    comprobacion: str
    archivo: str
    linea: int
    columna: int
    fragmento: str
    datos: dict = field(default_factory=dict)

    def __post_init__(self):
        fragmento = " ".join(self.fragmento.split())
        if len(fragmento) > LARGO_FRAGMENTO:
            fragmento = fragmento[: LARGO_FRAGMENTO - 1] + "…"
        self.fragmento = fragmento


@dataclass
class Informe:
    archivos_revisados: list[str] = field(default_factory=list)
    avisos: list[Aviso] = field(default_factory=list)
    errores_lectura: list[tuple[str, str]] = field(default_factory=list)  # (archivo, clave)

    def avisos_ordenados(self) -> list[Aviso]:
        orden = {a: i for i, a in enumerate(self.archivos_revisados)}
        return sorted(self.avisos, key=lambda a: (orden.get(a.archivo, 0), a.linea, a.columna))

    def recuento(self) -> dict[str, int]:
        return dict(Counter(a.comprobacion for a in self.avisos))

    def codigo_salida(self) -> int:
        if self.errores_lectura or not self.archivos_revisados:
            return 2
        return 1 if self.avisos else 0
