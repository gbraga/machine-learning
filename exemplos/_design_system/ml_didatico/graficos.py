"""Helpers Plotly: todo gráfico do design system passa por `estilizar`.

Uso típico (no graficos.py do exemplo):

    fig = go.Figure([pontos(x, y, "Treino", COR["treino"]), linha(gx, gy, "Modelo")])
    return estilizar(fig, x_titulo="Área (m²)", y_titulo="Preço (R$ mil)")
"""

from __future__ import annotations

from collections.abc import Sequence

import plotly.graph_objects as go

from .tokens import COR, FONTE

GRADE = "#e2e8f0"


def estilizar(
    fig: go.Figure,
    altura: int = 420,
    x_titulo: str | None = None,
    y_titulo: str | None = None,
    legenda: bool = True,
    **layout,
) -> go.Figure:
    """Aplica o visual padrão: fundo transparente, grade suave, legenda no topo."""
    fig.update_layout(
        template="plotly_white",
        height=altura,
        margin=dict(l=60, r=20, t=40, b=55),
        font=dict(family=FONTE, size=13),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        showlegend=legenda,
        hoverlabel=dict(font_size=13),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        **layout,
    )
    fig.update_xaxes(gridcolor=GRADE, zeroline=False)
    fig.update_yaxes(gridcolor=GRADE, zeroline=False)
    if x_titulo:
        fig.update_xaxes(title_text=x_titulo)
    if y_titulo:
        fig.update_yaxes(title_text=y_titulo)
    return fig


def pontos(
    x,
    y,
    nome: str,
    cor: str = COR["treino"],
    simbolo: str = "circle",
    vazio: bool = False,
    tamanho: int = 12,
    texto: Sequence[str] | None = None,
) -> go.Scatter:
    """Dispersão no padrão do DS. `vazio=True` = dado "escondido" (ex.: teste)."""
    return go.Scatter(
        x=x,
        y=y,
        mode="markers+text" if texto is not None else "markers",
        name=nome,
        text=texto,
        textposition="top center",
        textfont=dict(color=cor, size=14),
        marker=dict(
            size=tamanho,
            color="white" if vazio else cor,
            symbol=simbolo,
            line=dict(color=cor, width=2.5 if vazio else 1.5),
            opacity=0.95,
        ),
        hovertemplate="x = %{x}<br>y = %{y}<extra>" + nome + "</extra>",
    )


def linha(x, y, nome: str, cor: str = COR["modelo"], largura: float = 4, tracejada: bool = False,
          opacidade: float = 1.0, legenda: bool = True) -> go.Scatter:
    """Curva do modelo (grossa, violeta por padrão)."""
    return go.Scatter(
        x=x, y=y, mode="lines", name=nome, showlegend=legenda, opacity=opacidade,
        line=dict(color=cor, width=largura, dash="dash" if tracejada else None),
        hoverinfo="skip" if not legenda else None,
    )


def segmentos(x, y0, y1, nome: str = "Erro", cor: str = COR["erro"], legenda: bool = True) -> go.Scatter:
    """Vários segmentos verticais num único trace (resíduos, distâncias)."""
    xs, ys = [], []
    for xi, a, b in zip(x, y0, y1):
        xs += [xi, xi, None]
        ys += [a, b, None]
    return go.Scatter(
        x=xs, y=ys, mode="lines", name=nome, showlegend=legenda,
        line=dict(color=cor, width=2.5, dash="dot"), hoverinfo="skip",
    )


def ligacoes(x0, y0, x1, y1, nome: str = "Ligação", cor: str = COR["neutro"], legenda: bool = False) -> go.Scatter:
    """Segmentos livres (ponto → centróide, ponto → vizinho…)."""
    xs, ys = [], []
    for a, b, c, d in zip(x0, y0, x1, y1):
        xs += [a, c, None]
        ys += [b, d, None]
    return go.Scatter(x=xs, y=ys, mode="lines", name=nome, showlegend=legenda,
                      line=dict(color=cor, width=1.5), opacity=0.6, hoverinfo="skip")


def marcador(x, y, nome: str, cor: str = COR["destaque"], simbolo: str = "x", tamanho: int = 20,
             rotulo: str | None = None) -> go.Scatter:
    """Ponto especial grande (média, centróide, previsão ★)."""
    return go.Scatter(
        x=[x] if not isinstance(x, (list, tuple)) else x,
        y=[y] if not isinstance(y, (list, tuple)) else y,
        mode="markers+text" if rotulo else "markers",
        name=nome,
        text=[rotulo] if rotulo else None,
        textposition="middle right",
        textfont=dict(color=cor, size=15),
        marker=dict(size=tamanho, color=cor, symbol=simbolo, line=dict(color="white", width=2)),
    )


def faixa_com_folga(valores, folga: float = 0.25) -> list[float]:
    """[mín − folga, máx + folga] para fixar eixos e evitar que outliers achatem o gráfico."""
    lo, hi = float(min(valores)), float(max(valores))
    d = (hi - lo) * folga or 1.0
    return [lo - d, hi + d]
