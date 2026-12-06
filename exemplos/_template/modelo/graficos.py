"""Gráficos do exemplo, sempre com as cores semânticas do design system."""

from __future__ import annotations

import numpy as np
import plotly.graph_objects as go

from ml_didatico.graficos import estilizar, faixa_com_folga, linha, marcador, pontos, segmentos
from ml_didatico.tokens import COR


def fig_dados(y: np.ndarray, unidade: str) -> go.Figure:
    i = np.arange(1, len(y) + 1)
    fig = go.Figure(pontos(i, y, "Observações", COR["neutro"]))
    return estilizar(fig, x_titulo="Exemplo nº", y_titulo=unidade, legenda=False)


def fig_modelo(y: np.ndarray, c: float, unidade: str) -> go.Figure:
    i = np.arange(1, len(y) + 1)
    fig = go.Figure(
        [
            segmentos(i, y, np.full_like(y, c), "Erro"),
            linha([0.5, len(y) + 0.5], [c, c], "Modelo ŷ = c"),
            pontos(i, y, "Dados", COR["treino"]),
        ]
    )
    fig.update_yaxes(range=faixa_com_folga(list(y) + [c], 0.2))
    return estilizar(fig, x_titulo="Exemplo nº", y_titulo=unidade)


def fig_custo(hist: list[dict], i: int) -> go.Figure:
    it = [h["iter"] for h in hist]
    c = [h["custo"] for h in hist]
    fig = go.Figure(
        [
            linha(it, c, "Custo", COR["neutro"], largura=2),
            linha(it[: i + 1], c[: i + 1], "Percorrido", COR["erro"], largura=3),
            marcador(i, c[i], "Agora", COR["erro"], simbolo="circle", tamanho=16),
        ]
    )
    fig.update_yaxes(type="log")
    return estilizar(fig, altura=300, x_titulo="Iteração", y_titulo="Custo (MSE, log)", legenda=False)
