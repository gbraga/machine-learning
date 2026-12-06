"""Formatação de números no padrão brasileiro (vírgula decimal, ponto de milhar)."""

from __future__ import annotations

import math

_SOBRESCRITO = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
_SUBSCRITO = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def br(v: float, casas: int = 2) -> str:
    """1234.5 → '1.234,50'. Infinito/NaN viram '∞'/'—'."""
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return "—"
    if math.isinf(v):
        return "∞" if v > 0 else "−∞"
    s = f"{v:,.{casas}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def sig(v: float, n: int = 4) -> str:
    """Formata com n algarismos significativos: ótimo para coeficientes pequenos."""
    if v == 0 or v is None or not math.isfinite(v):
        return br(v, 0)
    casas = max(0, n - 1 - int(math.floor(math.log10(abs(v)))))
    return br(v, min(casas, 10))


def pct(v: float, casas: int = 1) -> str:
    """0.873 → '87,3%'."""
    return br(100 * v, casas) + "%"


def sobrescrito(n: int | str) -> str:
    """2 → '²' (para x², 10⁻³…)."""
    return str(n).translate(_SOBRESCRITO)


def subscrito(n: int | str) -> str:
    """0 → '₀' (para β₀, x₁…)."""
    return str(n).translate(_SUBSCRITO)
