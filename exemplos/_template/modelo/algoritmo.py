"""Matemática pura (NumPy), sem nada de interface.

TEMPLATE: substitua pelo algoritmo real. Regras:
- implemente "na mão" (sem scikit-learn) para cada número da tela ter uma linha legível;
- dados sintéticos com semente fixa, ajustados para MOSTRAR o fenômeno didático;
- valide contra uma referência (np.polyfit, sklearn…) num teste rápido.

Algoritmo de brinquedo usado no template: o "modelo da média", ŷ = c (uma constante).
O melhor c pelo erro quadrático é a média dos dados.
"""

from __future__ import annotations

import numpy as np

CONJUNTOS: dict[str, dict] = {
    "entregas": {
        "nome": "Tempo de entrega",
        "unidade": "min",
        "y": np.round(np.random.default_rng(1).normal(32, 6, 12), 1),
    },
    "notas": {
        "nome": "Notas da turma",
        "unidade": "pontos",
        "y": np.round(np.clip(np.random.default_rng(2).normal(6.8, 1.6, 12), 0, 10), 1),
    },
}


def mse(y: np.ndarray, c: float) -> float:
    """Erro quadrático médio de prever sempre c."""
    return float(np.mean((y - c) ** 2))


def gradiente(y: np.ndarray, taxa: float, n_iter: int, c0: float = 0.0) -> list[dict[str, float]]:
    """dJ/dc = −2·média(y − c). Cada passo: c ← c − taxa·dJ/dc."""
    c, hist = c0, []
    for i in range(n_iter + 1):
        g = float(-2 * np.mean(y - c))
        hist.append({"iter": i, "c": c, "custo": mse(y, c), "grad": g})
        c -= taxa * g
    return hist
