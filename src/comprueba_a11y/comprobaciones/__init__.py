"""Registro de comprobaciones, en el orden en que se muestran."""

from __future__ import annotations

from ..modelo import Comprobacion

COMPROBACIONES: list[Comprobacion] = []

REGISTRO: dict[str, Comprobacion] = {c.id: c for c in COMPROBACIONES}
