"""Estado da aplicação: navegação, controles e todos os valores calculados."""

from __future__ import annotations

import asyncio
from functools import lru_cache

import numpy as np
import plotly.graph_objects as go
import reflex as rx

from . import graficos as g
from .algoritmo import (
    DATASETS,
    ajustar_polinomio,
    coeficientes,
    curva_de_erros,
    gradiente_descendente,
    metricas,
    minimos_quadrados,
    mse,
)

ETAPAS: list[tuple[str, str]] = [
    ("O problema", "rocket"),
    ("Dados de entrada", "database"),
    ("Treino × teste", "split"),
    ("O modelo", "trending-up"),
    ("Medindo o erro", "ruler"),
    ("Mínimos quadrados", "calculator"),
    ("Gradiente descendente", "mountain"),
    ("Resultado", "trophy"),
    ("Quando a reta não basta", "circle-alert"),
    ("Features polinomiais", "sigma"),
    ("Escolhendo o grau", "sliders-horizontal"),
    ("Faça uma previsão", "wand-sparkles"),
    ("Resumo", "graduation-cap"),
]
TOTAL = len(ETAPAS)

POLI = DATASETS["combustivel"]  # cenário fixo da parte polinomial
LIN_PREV = DATASETS["imoveis"]  # cenário fixo da previsão linear
GRAU_MAX = 9
N_ITER = 40
CURVA = curva_de_erros(POLI, GRAU_MAX)
MELHOR_GRAU = min(CURVA, key=lambda c: c["teste"])["grau"]

# Faixas dos sliders do "chute manual" por conjunto de dados
FAIXAS = {
    "imoveis": {"b0": (-300.0, 400.0, 5.0, 100.0), "b1": (0.0, 8.0, 0.05, 2.0)},
    "combustivel": {"b0": (0.0, 15.0, 0.1, 8.0), "b1": (-0.05, 0.05, 0.001, 0.02)},
}


@lru_cache(maxsize=16)
def historico(dataset: str, taxa: str) -> list[dict[str, float]]:
    d = DATASETS[dataset]
    return gradiente_descendente(d.x_treino, d.y_treino, float(taxa), N_ITER)


# --------------------------------------------------------------------------- #
# Formatação pt-BR
# --------------------------------------------------------------------------- #
def br(v: float, casas: int = 2) -> str:
    if not np.isfinite(v):
        return "∞"
    s = f"{v:,.{casas}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def sig(v: float, n: int = 4) -> str:
    """Formata com n algarismos significativos (bom para coeficientes pequenos)."""
    if v == 0 or not np.isfinite(v):
        return br(v, 0)
    casas = max(0, n - 1 - int(np.floor(np.log10(abs(v)))))
    return br(v, min(casas, 10))


def termo(c: float, potencia: int, primeiro: bool) -> str:
    sinal = "−" if c < 0 else "+"
    corpo = sig(abs(c))
    var = "" if potencia == 0 else ("·x" if potencia == 1 else f"·x{_sobrescrito(potencia)}")
    if primeiro:
        return ("−" if c < 0 else "") + corpo + var
    return f" {sinal} {corpo}{var}"


def _sobrescrito(n: int) -> str:
    return str(n).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))


def equacao_poli(coefs: list[float]) -> str:
    return "ŷ = " + "".join(termo(c, i, i == 0) for i, c in enumerate(coefs))


class State(rx.State):
    passo: int = 0
    sidebar_aberta: bool = True
    dataset: str = "imoveis"

    b0: float = 100.0
    b1: float = 2.0

    taxa: str = "0.1"
    iteracao: int = 0
    animando: bool = False

    grau_feat: str = "2"
    grau: int = 1

    x_lin: float = 120.0
    x_poli: float = 80.0

    # ------------------------------------------------------------------ eventos
    @rx.event
    def ir_para(self, i: int):
        self.passo = max(0, min(TOTAL - 1, i))

    @rx.event
    def proxima(self):
        self.passo = min(TOTAL - 1, self.passo + 1)

    @rx.event
    def anterior(self):
        self.passo = max(0, self.passo - 1)

    @rx.event
    def alternar_sidebar(self):
        self.sidebar_aberta = not self.sidebar_aberta
        # o Plotly só se redimensiona com o resize da janela; avisamos após a troca de layout
        return rx.call_script("setTimeout(() => window.dispatchEvent(new Event('resize')), 60)")

    @rx.event
    def set_dataset(self, v: str | list[str]):
        v = v[0] if isinstance(v, list) else v
        if v in DATASETS:
            self.dataset = v
            self.b0 = FAIXAS[v]["b0"][3]
            self.b1 = FAIXAS[v]["b1"][3]
            self.iteracao = 0

    @rx.event
    def set_b0(self, v: list[float]):
        self.b0 = float(v[0])

    @rx.event
    def set_b1(self, v: list[float]):
        self.b1 = float(v[0])

    @rx.event
    def revelar_otimo(self):
        mq = self._mq()
        self.b0, self.b1 = mq["b0"], mq["b1"]

    @rx.event
    def set_taxa(self, v: str | list[str]):
        self.taxa = v[0] if isinstance(v, list) else v

    @rx.event
    def set_iteracao(self, v: list[float]):
        self.iteracao = int(v[0])

    @rx.event
    def ir_iter_zero(self):
        self.iteracao = 0
        self.animando = False

    @rx.event
    def avancar_iter(self, n: int):
        self.iteracao = max(0, min(N_ITER, self.iteracao + n))

    @rx.event(background=True)
    async def animar(self):
        async with self:
            if self.animando:
                self.animando = False
                return
            self.animando = True
            if self.iteracao >= N_ITER:
                self.iteracao = 0
        while True:
            await asyncio.sleep(0.18)
            async with self:
                if not self.animando or self.iteracao >= N_ITER:
                    self.animando = False
                    return
                self.iteracao += 1

    @rx.event
    def set_grau_feat(self, v: str | list[str]):
        self.grau_feat = v[0] if isinstance(v, list) else v

    @rx.event
    def set_grau(self, v: list[float]):
        self.grau = int(v[0])

    @rx.event
    def set_x_lin(self, v: list[float]):
        self.x_lin = float(v[0])

    @rx.event
    def set_x_poli(self, v: list[float]):
        self.x_poli = float(v[0])

    # ------------------------------------------------------- helpers (não-vars)
    def _mq(self) -> dict[str, float]:
        ds = DATASETS[self.dataset]
        return minimos_quadrados(ds.x_treino, ds.y_treino)

    # ------------------------------------------------------------ navegação
    @rx.var
    def progresso(self) -> int:
        return round(100 * (self.passo + 1) / TOTAL)

    @rx.var
    def titulo_passo(self) -> str:
        return ETAPAS[self.passo][0]

    @rx.var
    def eh_primeiro(self) -> bool:
        return self.passo == 0

    @rx.var
    def eh_ultimo(self) -> bool:
        return self.passo == TOTAL - 1

    # ------------------------------------------------------------ dataset
    @rx.var
    def ds_nome(self) -> str:
        return DATASETS[self.dataset].nome

    @rx.var
    def ds_descricao(self) -> str:
        return DATASETS[self.dataset].descricao

    @rx.var
    def ds_x(self) -> str:
        d = DATASETS[self.dataset]
        return f"{d.x_nome} ({d.x_unidade})"

    @rx.var
    def ds_y(self) -> str:
        d = DATASETS[self.dataset]
        return f"{d.y_nome} ({d.y_unidade})"

    @rx.var
    def ds_contagem(self) -> dict[str, str]:
        d = DATASETS[self.dataset]
        return {"total": str(len(d.x)), "treino": str(len(d.treino)), "teste": str(len(d.teste))}

    @rx.var
    def tabela_dados(self) -> list[dict[str, str]]:
        d = DATASETS[self.dataset]
        return [{"i": str(i + 1), "x": br(x, 0), "y": br(y, 2 if d.chave == "combustivel" else 0)}
                for i, (x, y) in enumerate(zip(d.x, d.y))]

    @rx.var
    def tabela_treino(self) -> list[dict[str, str]]:
        d = DATASETS[self.dataset]
        c = 2 if d.chave == "combustivel" else 0
        return [{"i": str(i + 1), "x": br(d.x[i], 0), "y": br(d.y[i], c)} for i in d.treino]

    @rx.var
    def tabela_teste(self) -> list[dict[str, str]]:
        d = DATASETS[self.dataset]
        return [{"i": str(i + 1), "x": br(d.x[i], 0)} for i in d.teste]

    @rx.var
    def fig_dados(self) -> go.Figure:
        return g.fig_dados(DATASETS[self.dataset])

    @rx.var
    def fig_split(self) -> go.Figure:
        return g.fig_split(DATASETS[self.dataset])

    # ------------------------------------------------------------ chute manual
    @rx.var
    def faixa_b0(self) -> list[float]:
        return list(FAIXAS[self.dataset]["b0"][:3])

    @rx.var
    def faixa_b1(self) -> list[float]:
        return list(FAIXAS[self.dataset]["b1"][:3])

    @rx.var
    def b0_txt(self) -> str:
        return sig(self.b0) if abs(self.b0) < 10 else br(self.b0, 1)

    @rx.var
    def b1_txt(self) -> str:
        return sig(self.b1)

    @rx.var
    def fig_manual(self) -> go.Figure:
        return g.fig_reta(DATASETS[self.dataset], self.b0, self.b1)

    @rx.var
    def fig_residuos(self) -> go.Figure:
        return g.fig_reta(DATASETS[self.dataset], self.b0, self.b1, residuos=True)

    @rx.var
    def tabela_residuos(self) -> list[dict[str, str]]:
        d = DATASETS[self.dataset]
        c = 2 if d.chave == "combustivel" else 0
        out = []
        for x, y in zip(d.x_treino, d.y_treino):
            yh = self.b0 + self.b1 * x
            e = y - yh
            out.append({"x": br(x, 0), "y": br(y, c), "yh": br(yh, c + 1), "e": br(e, c + 1), "e2": br(e * e, c + 1)})
        return out

    @rx.var
    def mse_manual(self) -> float:
        d = DATASETS[self.dataset]
        return mse(d.y_treino, self.b0 + self.b1 * d.x_treino)

    @rx.var
    def mse_otimo(self) -> float:
        d = DATASETS[self.dataset]
        mq = minimos_quadrados(d.x_treino, d.y_treino)
        return mse(d.y_treino, mq["b0"] + mq["b1"] * d.x_treino)

    @rx.var
    def mse_manual_txt(self) -> str:
        return br(self.mse_manual, 2)

    @rx.var
    def mse_otimo_txt(self) -> str:
        return br(self.mse_otimo, 2)

    @rx.var
    def qualidade_chute(self) -> int:
        """0–100: quão perto o chute está do melhor MSE possível."""
        if self.mse_manual <= 0:
            return 100
        return int(round(100 * self.mse_otimo / self.mse_manual))

    @rx.var
    def cor_chute(self) -> str:
        q = self.qualidade_chute
        return "grass" if q >= 90 else ("amber" if q >= 50 else "red")

    # ------------------------------------------------------------ mínimos quadrados
    @rx.var
    def mq(self) -> dict[str, str]:
        d = DATASETS[self.dataset]
        m = minimos_quadrados(d.x_treino, d.y_treino)
        return {
            "x_med": br(m["x_med"], 2),
            "y_med": br(m["y_med"], 2),
            "sxy": br(m["sxy"], 2),
            "sxx": br(m["sxx"], 2),
            "b1": sig(m["b1"], 4),
            "b0": sig(m["b0"], 4),
            "n": str(len(d.treino)),
        }

    @rx.var
    def tabela_mq(self) -> list[dict[str, str]]:
        d = DATASETS[self.dataset]
        xm, ym = float(d.x_treino.mean()), float(d.y_treino.mean())
        return [
            {"x": br(x, 0), "y": br(y, 2), "dx": br(x - xm, 2), "dy": br(y - ym, 2),
             "p": br((x - xm) * (y - ym), 2), "dx2": br((x - xm) ** 2, 2)}
            for x, y in zip(d.x_treino, d.y_treino)
        ]

    @rx.var
    def fig_mq(self) -> go.Figure:
        d = DATASETS[self.dataset]
        m = minimos_quadrados(d.x_treino, d.y_treino)
        return g.fig_reta(d, m["b0"], m["b1"], media=(m["x_med"], m["y_med"]), nome_reta="Reta de mínimos quadrados")

    # ------------------------------------------------------------ gradiente
    @rx.var
    def gd(self) -> dict[str, str]:
        h = historico(self.dataset, self.taxa)[self.iteracao]
        return {
            "b0": sig(h["b0"], 4), "b1": sig(h["b1"], 4), "custo": sig(h["custo"], 5),
            "g0": sig(h["g0"], 3), "g1": sig(h["g1"], 3), "iter": str(self.iteracao),
        }

    @rx.var
    def gd_status(self) -> dict[str, str]:
        h = historico(self.dataset, self.taxa)
        primeiro, ultimo = h[0]["custo"], h[-1]["custo"]
        if ultimo > primeiro:
            return {"txt": "Divergiu! Passo grande demais: cada salto passa do vale e piora.", "cor": "red"}
        oscila = any(h[k]["g1"] * h[k + 1]["g1"] < 0 for k in range(min(6, len(h) - 1)))
        if ultimo > self.mse_otimo * 1.05:
            return {"txt": "Lento: o passo é tão pequeno que 40 iterações não bastam.", "cor": "amber"}
        if oscila:
            return {"txt": "Convergiu oscilando: os passos atravessam o vale e voltam.", "cor": "orange"}
        return {"txt": "Convergiu suavemente até o mesmo resultado dos mínimos quadrados.", "cor": "grass"}

    @rx.var
    def fig_gd_ajuste(self) -> go.Figure:
        return g.fig_gd_ajuste(DATASETS[self.dataset], historico(self.dataset, self.taxa), self.iteracao)

    @rx.var
    def fig_gd_custo(self) -> go.Figure:
        return g.fig_gd_custo(historico(self.dataset, self.taxa), self.iteracao)

    # ------------------------------------------------------------ resultado
    @rx.var
    def resultado(self) -> dict[str, str]:
        d = DATASETS[self.dataset]
        m = minimos_quadrados(d.x_treino, d.y_treino)
        tr = metricas(d.y_treino, m["b0"] + m["b1"] * d.x_treino)
        te = metricas(d.y_teste, m["b0"] + m["b1"] * d.x_teste)
        direcao = "soma" if m["b1"] >= 0 else "tira"
        return {
            "eq": f"ŷ = {sig(m['b0'])} {'+' if m['b1'] >= 0 else '−'} {sig(abs(m['b1']))}·x",
            "r2_tr": br(tr["r2"], 3),
            "r2_te": br(te["r2"], 3),
            "rmse_te": br(te["rmse"], 2),
            "mae_te": br(te["mae"], 2),
            "unid_y": d.y_unidade,
            "interp": (
                f"Cada 1 {d.x_unidade} a mais {direcao}, em média, {sig(abs(m['b1']))} {d.y_unidade} "
                f"ao {d.y_nome.lower()}."
            ),
            "bom": "sim" if te["r2"] > 0.7 else "nao",
        }

    @rx.var
    def fig_resultado(self) -> go.Figure:
        d = DATASETS[self.dataset]
        m = minimos_quadrados(d.x_treino, d.y_treino)
        return g.fig_resultado(d, m["b0"], m["b1"])

    # ------------------------------------------------------------ parte polinomial
    @rx.var
    def fig_reta_na_curva(self) -> go.Figure:
        p = ajustar_polinomio(POLI.x_treino, POLI.y_treino, 1)
        return g.fig_poli(POLI, p, "Melhor reta possível", mostrar_teste=False)

    @rx.var
    def fig_residuos_padrao(self) -> go.Figure:
        p = ajustar_polinomio(POLI.x_treino, POLI.y_treino, 1)
        return g.fig_residuos_vs_x(POLI, POLI.y_treino - p(POLI.x_treino))

    @rx.var
    def r2_reta_na_curva(self) -> str:
        p = ajustar_polinomio(POLI.x_treino, POLI.y_treino, 1)
        return br(metricas(POLI.y_treino, p(POLI.x_treino))["r2"], 3)

    @rx.var
    def tabela_features(self) -> list[dict[str, str]]:
        return [
            {"x": br(x, 0), "x2": br(x**2, 0), "x3": br(x**3, 0), "y": br(y, 2)}
            for x, y in zip(POLI.x_treino, POLI.y_treino)
        ]

    @rx.var
    def feat_eq(self) -> dict[str, str]:
        gr = int(self.grau_feat)
        p = ajustar_polinomio(POLI.x_treino, POLI.y_treino, gr)
        r2 = metricas(POLI.y_treino, p(POLI.x_treino))["r2"]
        return {"eq": equacao_poli(coeficientes(p)), "r2": br(r2, 3)}

    @rx.var
    def fig_feat(self) -> go.Figure:
        gr = int(self.grau_feat)
        p = ajustar_polinomio(POLI.x_treino, POLI.y_treino, gr)
        reta = ajustar_polinomio(POLI.x_treino, POLI.y_treino, 1)
        return g.fig_poli(POLI, p, f"Polinômio de grau {gr}", mostrar_teste=False,
                          referencia=reta, nome_ref="Reta (grau 1)")

    @rx.var
    def fig_grau(self) -> go.Figure:
        p = ajustar_polinomio(POLI.x_treino, POLI.y_treino, self.grau)
        return g.fig_poli(POLI, p, f"Grau {self.grau}")

    @rx.var
    def fig_curva_erros(self) -> go.Figure:
        return g.fig_curva_erros(CURVA, self.grau, MELHOR_GRAU)

    @rx.var
    def diag_grau(self) -> dict[str, str]:
        c = CURVA[self.grau - 1]
        melhor = CURVA[MELHOR_GRAU - 1]["teste"]
        base = {"tr": br(c["treino"], 3), "te": br(c["teste"], 3), "eq": equacao_poli(
            coeficientes(ajustar_polinomio(POLI.x_treino, POLI.y_treino, self.grau)))}
        if self.grau < MELHOR_GRAU:
            return base | {"rotulo": "Underfitting", "cor": "amber",
                           "txt": "Modelo simples demais: erra no treino e no teste. Não captura a curva."}
        if c["teste"] <= 4 * melhor:
            return base | {"rotulo": "Bom ajuste", "cor": "grass",
                           "txt": "Captura o padrão real e generaliza: erro baixo também nos dados de teste."}
        if c["teste"] <= 10 * melhor:
            return base | {"rotulo": "Começando a decorar", "cor": "orange",
                           "txt": "O erro de treino ainda cai, mas o de teste já sobe: o modelo passa a seguir o ruído."}
        return base | {"rotulo": "Overfitting", "cor": "red",
                       "txt": "O modelo decorou o treino (erro ≈ 0 no grau 9) e erra feio em dados novos."}

    # ------------------------------------------------------------ previsão
    @rx.var
    def prev_lin(self) -> dict[str, str]:
        m = minimos_quadrados(LIN_PREV.x_treino, LIN_PREV.y_treino)
        y0 = m["b0"] + m["b1"] * self.x_lin
        fora = not (LIN_PREV.x_treino.min() <= self.x_lin <= LIN_PREV.x_treino.max())
        return {"x": br(self.x_lin, 0), "y": br(y0, 1), "fora": "sim" if fora else "nao"}

    @rx.var
    def fig_prev_lin(self) -> go.Figure:
        m = minimos_quadrados(LIN_PREV.x_treino, LIN_PREV.y_treino)
        y0 = m["b0"] + m["b1"] * self.x_lin
        return g.fig_previsao(LIN_PREV, lambda x: m["b0"] + m["b1"] * x, self.x_lin, y0, "Reta")

    @rx.var
    def prev_poli(self) -> dict[str, str]:
        p = ajustar_polinomio(POLI.x_treino, POLI.y_treino, self.grau)
        fora = not (POLI.x_treino.min() <= self.x_poli <= POLI.x_treino.max())
        return {"x": br(self.x_poli, 0), "y": br(float(p(self.x_poli)), 2), "fora": "sim" if fora else "nao",
                "grau": str(self.grau)}

    @rx.var
    def fig_prev_poli(self) -> go.Figure:
        p = ajustar_polinomio(POLI.x_treino, POLI.y_treino, self.grau)
        return g.fig_previsao(POLI, p, self.x_poli, float(p(self.x_poli)), f"Grau {self.grau}")
