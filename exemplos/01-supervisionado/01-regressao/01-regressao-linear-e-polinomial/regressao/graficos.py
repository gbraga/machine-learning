"""Fábrica de gráficos Plotly. Cada cor tem um significado fixo em todo o app."""

from __future__ import annotations

import numpy as np
import plotly.graph_objects as go

from .algoritmo import Dataset

# Paleta didática: a mesma cor sempre significa a mesma coisa.
TREINO = "#2563eb"  # azul: dados com resposta conhecida
TESTE = "#f59e0b"  # âmbar: dados guardados para avaliar
MODELO = "#7c3aed"  # violeta: o que o modelo prevê
RESIDUO = "#ef4444"  # vermelho: erro
MEDIA = "#10b981"  # verde: ponto médio (x̄, ȳ)
NEUTRO = "#64748b"
B0 = "#0891b2"  # ciano: intercepto
B1 = "#db2777"  # rosa: inclinação


def _base(fig: go.Figure, ds: Dataset | None = None, altura: int = 420, **kw) -> go.Figure:
    fig.update_layout(
        template="plotly_white",
        height=altura,
        margin=dict(l=60, r=20, t=40, b=55),
        font=dict(family="Inter, system-ui, sans-serif", size=13),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        hoverlabel=dict(font_size=13),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        **kw,
    )
    if ds is not None:
        fig.update_xaxes(title_text=f"{ds.x_nome} ({ds.x_unidade})")
        fig.update_yaxes(title_text=f"{ds.y_nome} ({ds.y_unidade})")
    fig.update_xaxes(gridcolor="#e2e8f0", zeroline=False)
    fig.update_yaxes(gridcolor="#e2e8f0", zeroline=False)
    return fig


def _faixa_y(ds: Dataset, folga: float = 0.25) -> list[float]:
    lo, hi = float(ds.y.min()), float(ds.y.max())
    d = (hi - lo) * folga
    return [lo - d, hi + d]


def _grade_x(ds: Dataset, extra: float = 0.04, n: int = 300) -> np.ndarray:
    lo, hi = float(ds.x.min()), float(ds.x.max())
    d = (hi - lo) * extra
    return np.linspace(lo - d, hi + d, n)


def _pontos(x, y, nome, cor, simbolo="circle", vazio=False, tamanho=12, texto=None) -> go.Scatter:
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


def _segmentos(x, y0, y1) -> tuple[list, list]:
    """Junta segmentos verticais num único trace (None separa os traços)."""
    xs, ys = [], []
    for xi, a, b in zip(x, y0, y1):
        xs += [xi, xi, None]
        ys += [a, b, None]
    return xs, ys


# --------------------------------------------------------------------------- #
def fig_dados(ds: Dataset) -> go.Figure:
    fig = go.Figure(_pontos(ds.x, ds.y, "Exemplos", NEUTRO, tamanho=13))
    return _base(fig, ds, showlegend=False)


def fig_split(ds: Dataset) -> go.Figure:
    fig = go.Figure(
        [
            _pontos(ds.x_treino, ds.y_treino, "Treino (resposta conhecida)", TREINO),
            _pontos(
                ds.x_teste,
                ds.y_teste,
                "Teste (resposta escondida)",
                TESTE,
                simbolo="diamond",
                vazio=True,
                tamanho=14,
                texto=["?"] * len(ds.teste),
            ),
        ]
    )
    return _base(fig, ds)


def fig_reta(
    ds: Dataset,
    b0: float,
    b1: float,
    residuos: bool = False,
    media: tuple[float, float] | None = None,
    nome_reta: str = "Modelo ŷ = β₀ + β₁·x",
) -> go.Figure:
    gx = _grade_x(ds)
    traces = []
    if residuos:
        y_hat = b0 + b1 * ds.x_treino
        sx, sy = _segmentos(ds.x_treino, ds.y_treino, y_hat)
        traces.append(
            go.Scatter(
                x=sx, y=sy, mode="lines", name="Erro (resíduo)",
                line=dict(color=RESIDUO, width=2.5, dash="dot"), hoverinfo="skip",
            )
        )
    traces.append(
        go.Scatter(x=gx, y=b0 + b1 * gx, mode="lines", name=nome_reta, line=dict(color=MODELO, width=4))
    )
    traces.append(_pontos(ds.x_treino, ds.y_treino, "Treino", TREINO))
    if media is not None:
        mx, my = media
        traces.append(
            go.Scatter(
                x=[mx], y=[my], mode="markers+text", name="Ponto médio (x̄, ȳ)",
                text=["  (x̄, ȳ)"], textposition="middle right", textfont=dict(color=MEDIA, size=15),
                marker=dict(size=20, color=MEDIA, symbol="x", line=dict(color="white", width=2)),
            )
        )
    fig = go.Figure(traces)
    if media is not None:
        fig.add_vline(x=media[0], line=dict(color=MEDIA, dash="dash", width=1.5))
        fig.add_hline(y=media[1], line=dict(color=MEDIA, dash="dash", width=1.5))
    fig.update_yaxes(range=_faixa_y(ds))
    return _base(fig, ds)


def fig_gd_ajuste(ds: Dataset, hist: list[dict], i: int) -> go.Figure:
    gx = _grade_x(ds)
    traces = []
    # "rastro" das retas anteriores, cada vez mais forte
    passos = list(range(0, i, max(1, i // 8)))
    for k, j in enumerate(passos):
        h = hist[j]
        traces.append(
            go.Scatter(
                x=gx, y=h["b0"] + h["b1"] * gx, mode="lines", showlegend=False, hoverinfo="skip",
                line=dict(color=MODELO, width=1.5), opacity=0.08 + 0.3 * (k + 1) / (len(passos) + 1),
            )
        )
    h = hist[i]
    traces.append(
        go.Scatter(x=gx, y=h["b0"] + h["b1"] * gx, mode="lines", name=f"Reta na iteração {i}",
                   line=dict(color=MODELO, width=4))
    )
    traces.append(_pontos(ds.x_treino, ds.y_treino, "Treino", TREINO))
    fig = go.Figure(traces)
    fig.update_yaxes(range=_faixa_y(ds, 0.6))
    return _base(fig, ds, altura=360)


def fig_gd_custo(hist: list[dict], i: int) -> go.Figure:
    it = [h["iter"] for h in hist]
    c = [h["custo"] for h in hist]
    fig = go.Figure(
        [
            go.Scatter(x=it, y=c, mode="lines", name="Custo (MSE)", line=dict(color=NEUTRO, width=2)),
            go.Scatter(x=it[: i + 1], y=c[: i + 1], mode="lines+markers", name="Percorrido",
                       line=dict(color=RESIDUO, width=3), marker=dict(size=5)),
            go.Scatter(x=[i], y=[c[i]], mode="markers", name="Agora",
                       marker=dict(size=16, color=RESIDUO, line=dict(color="white", width=2))),
        ]
    )
    fig.update_yaxes(type="log", title_text="Custo J (MSE, escala log)")
    fig.update_xaxes(title_text="Iteração")
    return _base(fig, altura=300, showlegend=False)


def fig_resultado(ds: Dataset, b0: float, b1: float) -> go.Figure:
    gx = _grade_x(ds)
    y_hat_teste = b0 + b1 * ds.x_teste
    sx, sy = _segmentos(ds.x_teste, ds.y_teste, y_hat_teste)
    fig = go.Figure(
        [
            go.Scatter(x=gx, y=b0 + b1 * gx, mode="lines", name="Modelo treinado", line=dict(color=MODELO, width=4)),
            go.Scatter(x=sx, y=sy, mode="lines", name="Erro no teste", line=dict(color=RESIDUO, width=2.5, dash="dot")),
            _pontos(ds.x_treino, ds.y_treino, "Treino", TREINO, tamanho=10),
            _pontos(ds.x_teste, ds.y_teste, "Teste (agora revelado)", TESTE, simbolo="diamond", tamanho=15),
        ]
    )
    fig.update_yaxes(range=_faixa_y(ds))
    return _base(fig, ds)


def fig_residuos_vs_x(ds: Dataset, residuos: np.ndarray) -> go.Figure:
    sx, sy = _segmentos(ds.x_treino, np.zeros_like(residuos), residuos)
    fig = go.Figure(
        [
            go.Scatter(x=sx, y=sy, mode="lines", line=dict(color=RESIDUO, width=2), hoverinfo="skip", showlegend=False),
            go.Scatter(x=ds.x_treino, y=residuos, mode="markers", name="Resíduo",
                       marker=dict(size=12, color=RESIDUO, line=dict(color="white", width=1.5))),
        ]
    )
    fig.add_hline(y=0, line=dict(color=NEUTRO, width=2))
    fig.update_xaxes(title_text=f"{ds.x_nome} ({ds.x_unidade})")
    fig.update_yaxes(title_text="Resíduo (y − ŷ)")
    return _base(fig, altura=300, showlegend=False)


def fig_poli(
    ds: Dataset,
    modelo,
    nome: str,
    mostrar_teste: bool = True,
    referencia=None,
    nome_ref: str = "",
) -> go.Figure:
    gx = _grade_x(ds, extra=0.02, n=500)
    traces = []
    if referencia is not None:
        traces.append(
            go.Scatter(x=gx, y=referencia(gx), mode="lines", name=nome_ref,
                       line=dict(color=NEUTRO, width=2, dash="dash"))
        )
    traces.append(go.Scatter(x=gx, y=modelo(gx), mode="lines", name=nome, line=dict(color=MODELO, width=4)))
    traces.append(_pontos(ds.x_treino, ds.y_treino, "Treino", TREINO))
    if mostrar_teste:
        traces.append(_pontos(ds.x_teste, ds.y_teste, "Teste", TESTE, simbolo="diamond", tamanho=14))
    fig = go.Figure(traces)
    fig.update_yaxes(range=_faixa_y(ds, 0.45))
    return _base(fig, ds)


def fig_curva_erros(curva: list[dict], grau: int, melhor: int) -> go.Figure:
    g = [c["grau"] for c in curva]
    piso = 1e-3  # erro de treino do grau máximo é ~0 (interpolação exata); evita esmagar o eixo log
    treino = [max(c["treino"], piso) for c in curva]
    fig = go.Figure(
        [
            go.Scatter(x=g, y=treino, mode="lines+markers", name="Erro no treino",
                       line=dict(color=TREINO, width=3), marker=dict(size=9)),
            go.Scatter(x=g, y=[c["teste"] for c in curva], mode="lines+markers", name="Erro no teste",
                       line=dict(color=TESTE, width=3), marker=dict(size=9, symbol="diamond")),
        ]
    )
    fig.add_vrect(x0=0.5, x1=melhor - 0.5, fillcolor="#fde68a", opacity=0.25, line_width=0,
                  annotation_text="underfitting", annotation_position="top left")
    fig.add_vrect(x0=melhor + 2.5, x1=max(g) + 0.5, fillcolor="#fecaca", opacity=0.3, line_width=0,
                  annotation_text="overfitting", annotation_position="top right")
    if curva[-1]["treino"] < piso:
        fig.add_annotation(x=g[-1], y=np.log10(piso), text="≈ 0: decorou o treino", showarrow=True,
                           arrowhead=2, ax=-70, ay=-30, font=dict(color=TREINO, size=12))
    fig.add_vline(x=grau, line=dict(color=MODELO, width=3))
    fig.update_yaxes(type="log", title_text="MSE (escala log)", exponentformat="power")
    fig.update_xaxes(title_text="Grau do polinômio", dtick=1)
    return _base(fig, altura=340)


def fig_previsao(ds: Dataset, modelo, x0: float, y0: float, nome: str) -> go.Figure:
    lo = min(float(ds.x.min()), x0)
    hi = max(float(ds.x.max()), x0)
    d = (hi - lo) * 0.04
    gx = np.linspace(lo - d, hi + d, 400)
    fig = go.Figure(
        [
            go.Scatter(x=gx, y=modelo(gx), mode="lines", name=nome, line=dict(color=MODELO, width=4)),
            _pontos(ds.x_treino, ds.y_treino, "Treino", TREINO, tamanho=9),
            go.Scatter(
                x=[x0], y=[y0], mode="markers", name="Sua previsão",
                marker=dict(size=24, color=RESIDUO, symbol="star", line=dict(color="white", width=2)),
            ),
        ]
    )
    fig.add_shape(type="line", x0=x0, x1=x0, y0=-1e9, y1=y0, line=dict(color=RESIDUO, dash="dot", width=2))
    fig.add_vrect(x0=float(ds.x_treino.min()), x1=float(ds.x_treino.max()), fillcolor="#dbeafe",
                  opacity=0.35, line_width=0, layer="below",
                  annotation_text="faixa vista no treino", annotation_position="top left")
    faixa = _faixa_y(ds, 0.45)
    fig.update_yaxes(range=[min(faixa[0], y0 - 1), max(faixa[1], y0 + 1)] if np.isfinite(y0) else faixa)
    return _base(fig, ds, altura=360, showlegend=False)
