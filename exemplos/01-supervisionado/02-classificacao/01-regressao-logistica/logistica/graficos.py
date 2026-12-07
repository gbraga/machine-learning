"""Gráficos do exemplo, sempre com as cores semânticas do design system.

Convenção da aula de classificação: a COR é a classe (CATEGORIAS[0] = classe 0,
CATEGORIAS[1] = classe 1) e a FORMA é o papel do dado (● treino, ◇ teste).
O modelo (curva, fronteira) é sempre violeta; erros de classificação, anel vermelho.
"""

from __future__ import annotations

import numpy as np
import plotly.graph_objects as go

from ml_didatico.graficos import estilizar, faixa_com_folga, linha, marcador, pontos, segmentos
from ml_didatico.tokens import CATEGORIAS, COR, TEXTO_SUAVE

from .algoritmo import Conjunto, perda_ponto, prob, quadraticas, sigmoide

CLASSE = (CATEGORIAS[0], CATEGORIAS[1])


def _rgba(hex_cor: str, alfa: float) -> str:
    h = hex_cor.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{alfa})"


# Fundo do mapa de probabilidade: classe 0 clarinha → branco (p = 0,5) → classe 1 clarinha
ESCALA_PROB = [[0.0, _rgba(CLASSE[0], 0.38)], [0.5, "rgba(255,255,255,0.15)"], [1.0, _rgba(CLASSE[1], 0.42)]]


def _jitter(n: int, amplitude: float = 0.035) -> np.ndarray:
    """Pequeno deslocamento vertical fixo, para pontos com o mesmo x não se sobreporem."""
    return amplitude * np.sin(np.arange(n) * 2.399)  # ângulo áureo: espalha sem padrão visível


def _pontos_classe(x, y, classes, nomes, teste=False, tamanho=12, mostrar_legenda=True):
    traces = []
    for k in (0, 1):
        m = classes == k
        if not m.any():
            continue
        t = pontos(x[m], y[m], f"{nomes[k]} ({'teste' if teste else 'treino'})", CLASSE[k],
                   simbolo="diamond" if teste else "circle", vazio=teste, tamanho=tamanho)
        t.showlegend = mostrar_legenda
        traces.append(t)
    return traces


def _aneis_erro(x, y, nome="Erro de classificação"):
    return go.Scatter(x=x, y=y, mode="markers", name=nome,
                      marker=dict(size=24, color="rgba(0,0,0,0)", line=dict(color=COR["erro"], width=3)),
                      hoverinfo="skip")


# --------------------------------------------------------------------------- #
# 1D: aprovação
# --------------------------------------------------------------------------- #
def fig_faixa(C: Conjunto, teste: str = "oculto") -> go.Figure:
    """Dados 1D: classe no eixo y (0/1). teste = 'nenhum' | 'oculto' | 'revelado'."""
    x, y = C.X_tr[:, 0], C.y_tr
    traces = _pontos_classe(x, y + _jitter(len(y)), y, C.classes)
    xt = C.X_te[:, 0]
    if teste == "oculto":
        traces.append(pontos(xt, np.full(len(xt), 0.5), "Teste (resposta escondida)", COR["neutro"],
                             simbolo="diamond", vazio=True, tamanho=14, texto=["?"] * len(xt)))
    elif teste == "revelado":
        traces += _pontos_classe(xt, C.y_te + _jitter(len(xt), 0.06), C.y_te, C.classes, teste=True, tamanho=14)
    fig = go.Figure(traces)
    fig.update_yaxes(tickvals=[0, 1], ticktext=[f"0 · {C.classes[0]}", f"1 · {C.classes[1]}"], range=[-0.3, 1.3])
    fig.update_xaxes(range=[0, 10])
    return estilizar(fig, altura=380, x_titulo=C.features[0], y_titulo="Classe (y)")


def fig_reta(C: Conjunto, b0: float, b1: float, x_extra: list[float], erros: np.ndarray) -> go.Figure:
    """Regressão LINEAR nos rótulos 0/1: o que dá errado."""
    x, y = C.X_tr[:, 0], C.y_tr
    xmax = max([10.0] + [v + 1 for v in x_extra])
    gx = np.array([0, xmax])
    corte = (0.5 - b0) / b1
    traces = [
        go.Scatter(x=[0, xmax, xmax, 0], y=[1, 1, 1.6, 1.6], fill="toself", mode="none",
                   fillcolor=_rgba(COR["erro"], 0.07), hoverinfo="skip", showlegend=False),
        go.Scatter(x=[0, xmax, xmax, 0], y=[0, 0, -0.6, -0.6], fill="toself", mode="none",
                   fillcolor=_rgba(COR["erro"], 0.07), hoverinfo="skip", showlegend=False),
        linha(gx, b0 + b1 * gx, "Reta ŷ = β₀ + β₁x"),
        linha([0, xmax], [0.5, 0.5], "ŷ = 0,5", COR["neutro"], largura=1.5, tracejada=True),
        linha([corte, corte], [-0.6, 1.6], f"Corte: x = {corte:.1f} h".replace(".", ","), COR["modelo"],
              largura=2, tracejada=True),
        *_pontos_classe(x, y + _jitter(len(y)), y, C.classes),
    ]
    if x_extra:
        traces.append(marcador(x_extra, [1.0] * len(x_extra), f"Aluno extremo ({x_extra[0]:g} h)", CLASSE[1],
                               simbolo="star", tamanho=22))
    if erros.any():
        traces.append(_aneis_erro(x[erros], (y + _jitter(len(y)))[erros]))
    fig = go.Figure(traces)
    fig.add_annotation(x=xmax * 0.03, y=1.45, text="ŷ > 1: “probabilidade” acima de 100%?", showarrow=False,
                       xanchor="left", font=dict(color=COR["erro"], size=12))
    fig.add_annotation(x=xmax * 0.03, y=-0.45, text="ŷ < 0: abaixo de 0%?", showarrow=False, xanchor="left",
                       font=dict(color=COR["erro"], size=12))
    fig.update_yaxes(range=[-0.6, 1.6], tickvals=[0, 0.5, 1])
    fig.update_xaxes(range=[0, xmax])
    return estilizar(fig, altura=420, x_titulo=C.features[0], y_titulo="ŷ")


def fig_sigmoide(C: Conjunto, beta: np.ndarray, com_perda: bool = False, altura: int = 400,
                 marcas: list[float] | None = None) -> go.Figure:
    """Curva p = σ(β₀ + β₁x) sobre os dados de treino. com_perda: segmentos y → p."""
    x, y = C.X_tr[:, 0], C.y_tr
    gx = np.linspace(0, 10, 300)
    gp = sigmoide(beta[0] + beta[1] * gx)
    yj = y + _jitter(len(y))
    traces = [linha([0, 10], [0.5, 0.5], "p = 0,5", COR["neutro"], largura=1.5, tracejada=True)]
    if com_perda:
        traces.append(segmentos(x, yj, prob(C.X_tr, beta), "Distância até a resposta"))
    traces.append(linha(gx, gp, "p = σ(β₀ + β₁x)"))
    traces += _pontos_classe(x, yj, y, C.classes)
    if abs(beta[1]) > 1e-9:
        corte = -beta[0] / beta[1]
        if 0 <= corte <= 10:
            traces.append(linha([corte, corte], [-0.15, 1.15], f"Corte p = 0,5: x = {corte:.1f}".replace(".", ","),
                                COR["modelo"], largura=1.5, tracejada=True))
    for i, h in enumerate(marcas or []):
        traces.append(marcador(h, float(sigmoide(beta[0] + beta[1] * h)), "x" if i == 0 else "x + 1",
                               COR["erro"] if i else COR["destaque"], simbolo="circle", tamanho=14))
    fig = go.Figure(traces)
    fig.update_yaxes(range=[-0.15, 1.15], tickvals=[0, 0.25, 0.5, 0.75, 1])
    fig.update_xaxes(range=[0, 10])
    return estilizar(fig, altura=altura, x_titulo=C.features[0], y_titulo="p = P(aprovado)")


def fig_curva_perda() -> go.Figure:
    """Para um exemplo com y = 1: −ln p (log-loss) × (1 − p)² (erro quadrático)."""
    p = np.linspace(0.005, 1, 300)
    fig = go.Figure([
        linha(p, -np.log(p), "Log-loss: −ln p", COR["erro"], largura=4),
        linha(p, (1 - p) ** 2, "Erro quadrático: (1 − p)²", COR["neutro"], largura=3, tracejada=True),
    ])
    fig.add_annotation(x=0.03, y=4.6, text="p = 0,01 e o certo era 1<br>custa 4,6", showarrow=True, ax=70, ay=10,
                       font=dict(color=COR["erro"], size=12), arrowcolor=COR["erro"])
    fig.update_yaxes(range=[0, 5.2])
    return estilizar(fig, altura=280, x_titulo="p que o modelo deu (a resposta certa era y = 1)",
                     y_titulo="custo do exemplo")


def fig_custo(hist: list[dict], i: int, otimo: float | None = None, altura: int = 280) -> go.Figure:
    it = [h["iter"] for h in hist]
    c = [h["custo"] for h in hist]
    traces = [
        linha(it, c, "Log-loss", COR["neutro"], largura=2),
        linha(it[: i + 1], c[: i + 1], "Percorrido", COR["erro"], largura=3),
        marcador(i, c[i], "Agora", COR["erro"], simbolo="circle", tamanho=14),
    ]
    if otimo is not None:
        traces.append(linha([0, it[-1]], [otimo, otimo], "Mínimo", COR["destaque"], largura=1.5, tracejada=True))
    fig = go.Figure(traces)
    fig.update_yaxes(range=[0, max(c) * 1.08])
    return estilizar(fig, altura=altura, x_titulo="Iteração", y_titulo="Log-loss (treino)", legenda=False)


def fig_logodds(beta: np.ndarray, h: float) -> go.Figure:
    """ln(chances) = β₀ + β₁x é uma RETA: +1 em x soma β₁ no log das chances."""
    gx = np.linspace(0, 10, 50)
    z0, z1 = beta[0] + beta[1] * h, beta[0] + beta[1] * (h + 1)
    fig = go.Figure([
        linha(gx, beta[0] + beta[1] * gx, "ln(chances) = β₀ + β₁x"),
        linha([h, h + 1, h + 1], [z0, z0, z1], "+1 hora → +β₁", COR["erro"], largura=2.5, tracejada=True),
        marcador(h, z0, "x", COR["destaque"], simbolo="circle", tamanho=14),
        marcador(h + 1, z1, "x + 1", COR["erro"], simbolo="circle", tamanho=14),
    ])
    fig.add_annotation(x=h + 1, y=(z0 + z1) / 2, text=f" +β₁ = +{beta[1]:.2f}".replace(".", ","), showarrow=False,
                       xanchor="left", font=dict(color=COR["erro"], size=13))
    fig.update_xaxes(range=[0, 11])
    return estilizar(fig, altura=280, x_titulo="Horas de estudo", y_titulo="ln(chances)", legenda=False)


# --------------------------------------------------------------------------- #
# 2D: mapa de probabilidade + fronteira de decisão
# --------------------------------------------------------------------------- #
def _faixas(C: Conjunto):
    X = np.vstack([C.X_tr, C.X_te])
    return faixa_com_folga(X[:, 0], 0.08), faixa_com_folga(X[:, 1], 0.08)


def fig_mapa(
    C: Conjunto,
    beta: np.ndarray,
    limiar: float = 0.5,
    treino: str = "cheio",          # "cheio" | "apagado" | "nenhum"
    teste: bool = False,
    marcar_erros: bool = False,
    centro_quad: np.ndarray | None = None,
    novo: tuple[float, float] | None = None,
    altura: int = 440,
    fronteira: bool = True,
) -> go.Figure:
    (x0, x1), (y0, y1) = _faixas(C)
    gx, gy = np.linspace(x0, x1, 90), np.linspace(y0, y1, 90)
    GX, GY = np.meshgrid(gx, gy)
    grade = np.column_stack([GX.ravel(), GY.ravel()])

    def feats(X):
        return quadraticas(X, centro_quad) if centro_quad is not None else X

    P = prob(feats(grade), beta).reshape(GX.shape)
    traces: list = []
    if fronteira:
        traces += [
        go.Heatmap(x=gx, y=gy, z=P, zmin=0, zmax=1, colorscale=ESCALA_PROB, showscale=False,
                   hovertemplate="p = %{z:.2f}<extra></extra>"),
        go.Contour(x=gx, y=gy, z=P, showscale=False, hoverinfo="skip", name=f"Fronteira (p = {limiar:.2f})".replace(".", ","),
                   contours=dict(start=limiar, end=limiar, size=1, coloring="none"),
                   line=dict(color=COR["modelo"], width=4), showlegend=True),
        ]
    if treino != "nenhum":
        for t in _pontos_classe(C.X_tr[:, 0], C.X_tr[:, 1], C.y_tr, C.classes, tamanho=10):
            if treino == "apagado":
                t.marker.opacity = 0.35
            traces.append(t)
    if teste:
        traces += _pontos_classe(C.X_te[:, 0], C.X_te[:, 1], C.y_te, C.classes, teste=True, tamanho=13)
    if marcar_erros:
        Xs = C.X_te if teste else C.X_tr
        ys = C.y_te if teste else C.y_tr
        errado = (prob(feats(Xs), beta) >= limiar).astype(int) != ys
        if errado.any():
            traces.append(_aneis_erro(Xs[errado, 0], Xs[errado, 1]))
    if novo is not None:
        traces.append(marcador(novo[0], novo[1], "Novo e-mail", COR["erro"], simbolo="star", tamanho=26,
                               rotulo=" novo"))
    fig = go.Figure(traces)
    fig.update_xaxes(range=[x0, x1])
    fig.update_yaxes(range=[y0, y1])
    return estilizar(fig, altura=altura, x_titulo=C.features[0], y_titulo=C.features[1])


def fig_limiar(y: np.ndarray, p: np.ndarray, limiar: float) -> go.Figure:
    """Precisão e recall (no teste) para cada limiar."""
    ts = np.round(np.arange(0.05, 0.951, 0.05), 2)
    prec, rec = [], []
    for t in ts:
        yh = p >= t
        vp = np.sum(yh & (y == 1))
        prec.append(vp / yh.sum() if yh.sum() else 1.0)
        rec.append(vp / (y == 1).sum())
    fig = go.Figure([
        linha(ts, prec, "Precisão", COR["modelo"], largura=3),
        linha(ts, rec, "Recall", COR["destaque"], largura=3),
        linha([limiar, limiar], [0, 1.05], "Seu limiar", COR["erro"], largura=2, tracejada=True),
    ])
    fig.update_yaxes(range=[0, 1.05], tickformat=".0%")
    fig.update_xaxes(range=[0, 1])
    fig.update_layout(separators=",.")
    return estilizar(fig, altura=260, x_titulo="Limiar", y_titulo="no teste")


def fig_perdas_barras(C: Conjunto, beta: np.ndarray) -> go.Figure:
    """Custo de cada aluno (barra) para os β atuais: os erros confiantes saltam aos olhos."""
    x, y = C.X_tr[:, 0], C.y_tr
    perdas = perda_ponto(y, prob(C.X_tr, beta))
    ordem = np.argsort(x, kind="stable")
    pos = np.arange(len(ordem))
    fig = go.Figure(go.Bar(
        x=pos, y=perdas[ordem], marker_color=[CLASSE[y[i]] for i in ordem],
        hovertemplate="custo %{y:.2f}<extra></extra>",
    ))
    fig.update_xaxes(tickvals=pos, ticktext=[f"{x[i]:g}".replace(".", ",") for i in ordem],
                     tickfont=dict(size=10, color=TEXTO_SUAVE))
    return estilizar(fig, altura=250, x_titulo="Alunos de treino (horas de estudo)", y_titulo="custo",
                     legenda=False)
