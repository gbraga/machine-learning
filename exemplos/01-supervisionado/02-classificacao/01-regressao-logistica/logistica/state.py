"""Estado do exemplo. Navegação, sidebar e animação vêm de EstadoAula."""

from __future__ import annotations

from functools import lru_cache
from typing import ClassVar

import numpy as np
import plotly.graph_objects as go
import reflex as rx

from ml_didatico import EstadoAula, br, pct, sig

from . import graficos as g
from .algoritmo import (
    APROVACAO,
    CENTRO_QUALIDADE,
    EXTREMO_H,
    QUALIDADE,
    SPAM,
    acuracia,
    confusao,
    gradiente_descendente,
    log_loss,
    logit,
    metricas,
    newton,
    perda_ponto,
    prob,
    quadraticas,
    regressao_linear,
    sigmoide,
)

N_ITER = 40
TAXAS = {"0.1": 0.1, "0.5": 0.5, "2": 2.0}
TAXA_SPAM = 3.0

A, S, Q = APROVACAO, SPAM, QUALIDADE

# Referências calculadas uma vez
BETA_1D = newton(A.X_tr, A.y_tr)                                    # ótimo exato (1D)
CUSTO_OTIMO_1D = log_loss(A.y_tr, prob(A.X_tr, BETA_1D))
HIST_SPAM = gradiente_descendente(S.X_tr, S.y_tr, TAXA_SPAM, N_ITER)
BETA_SPAM = HIST_SPAM[-1]["beta"]                                    # o modelo treinado (2D)
P_TE_SPAM = prob(S.X_te, BETA_SPAM)
BETA_Q = {
    "lin": gradiente_descendente(Q.X_tr, Q.y_tr, 3.0, 300)[-1]["beta"],
    "quad": gradiente_descendente(quadraticas(Q.X_tr, CENTRO_QUALIDADE), Q.y_tr, 3.0, 300)[-1]["beta"],
}
# Exemplo da etapa 1: um e-mail com 7 palavras suspeitas por 100 e 25% de maiúsculas
P_EXEMPLO = float(prob(np.array([[7.0, 25.0]]), BETA_SPAM)[0])


# Figuras que não dependem de controle nenhum
FIG_TREINO_TESTE = g.fig_faixa(A, "oculto")
FIG_CURVA_PERDA = g.fig_curva_perda()


@lru_cache(maxsize=8)
def historico_1d(taxa: str) -> list[dict]:
    """Cache por argumento EXPLÍCITO: o Reflex rastreia dependências só dentro do @rx.var."""
    return gradiente_descendente(A.X_tr, A.y_tr, TAXAS[taxa], N_ITER)


def _beta_txt(beta) -> dict[str, str]:
    return {f"b{i}": sig(float(b), 3) for i, b in enumerate(beta)}


def _sinal(v: float, casas: int = 2) -> str:
    """'+ 1,09' ou '− 1,09', para montar fórmulas com números."""
    return ("+ " if v >= 0 else "− ") + br(abs(v), casas)


def _matriz(c: dict[str, int]) -> dict[str, str]:
    m = metricas(c)
    return {**{k: str(v) for k, v in c.items()}, "acuracia": pct(m["acuracia"], 0),
            "precisao": pct(m["precisao"], 0), "recall": pct(m["recall"], 0)}


class State(EstadoAula, rx.State):
    ITER_MAX: ClassVar[int] = N_ITER

    dados_vis: str = "aprovacao"   # etapa 2
    extremo: str = "sem"           # etapa 4
    b0: float = -2.0               # etapas 5 e 6 (modelo à mão)
    b1: float = 0.6
    taxa: str = "0.5"              # etapa 7
    horas: float = 4.0             # etapa 8
    limiar: float = 0.5            # etapas 11 e 13
    feats_q: str = "lin"           # etapa 12
    novo_x1: float = 5.0           # etapa 13
    novo_x2: float = 18.0

    # ------------------------------------------------------------ eventos
    @staticmethod
    def _str(v: str | list[str]) -> str:
        return v[0] if isinstance(v, list) else v

    @rx.event
    def set_dados_vis(self, v: str | list[str]):
        self.dados_vis = self._str(v)

    @rx.event
    def set_extremo(self, v: str | list[str]):
        self.extremo = self._str(v)

    @rx.event
    def set_b0(self, v: list[float]):  # sem throttle: perderia o último valor do arraste
        self.b0 = float(v[0])

    @rx.event
    def set_b1(self, v: list[float]):
        self.b1 = float(v[0])

    @rx.event
    def revelar_otimo(self):
        self.b0, self.b1 = round(float(BETA_1D[0]), 2), round(float(BETA_1D[1]), 2)

    @rx.event
    def set_taxa(self, v: str | list[str]):
        self.taxa = self._str(v)
        self.iteracao = 0

    @rx.event
    def set_horas(self, v: list[float]):
        self.horas = float(v[0])

    @rx.event
    def set_limiar(self, v: list[float]):
        self.limiar = round(float(v[0]), 2)

    @rx.event
    def set_feats_q(self, v: str | list[str]):
        self.feats_q = self._str(v)

    @rx.event
    def set_novo_x1(self, v: list[float]):
        self.novo_x1 = float(v[0])

    @rx.event
    def set_novo_x2(self, v: list[float]):
        self.novo_x2 = float(v[0])

    # ------------------------------------------------------------ 2 · dados
    @rx.var
    def tabela_dados(self) -> list[dict[str, str]]:
        C = A if self.dados_vis == "aprovacao" else S
        linhas = []
        for i, (x, y) in enumerate(zip(C.X_tr, C.y_tr)):
            linha = {"i": str(i + 1), "x1": br(float(x[0]), 1), "y": f"{y} · {C.classes[y]}"}
            if C.X_tr.shape[1] > 1:
                linha["x2"] = br(float(x[1]), 1)
            linhas.append(linha)
        return linhas

    @rx.var
    def fig_dados(self) -> go.Figure:
        if self.dados_vis == "aprovacao":
            return g.fig_faixa(A, "nenhum")
        return g.fig_mapa(S, np.zeros(3), fronteira=False)

    # ------------------------------------------------------------ 4 · por que não uma reta
    @rx.var
    def reta(self) -> dict[str, str]:
        x, y = A.X_tr[:, 0], A.y_tr
        xs, ys = (np.r_[x, EXTREMO_H], np.r_[y, 1]) if self.extremo == "com" else (x, y)
        b0, b1 = regressao_linear(xs, ys)
        acertos = int(np.sum(((b0 + b1 * x) >= 0.5).astype(int) == y))
        return {"b0": br(b0, 3), "b1": br(b1, 3), "corte": br((0.5 - b0) / b1, 1),
                "acertos": f"{acertos} de {len(y)}", "p10": pct(b0 + b1 * 10, 0)}

    @rx.var
    def fig_reta(self) -> go.Figure:
        x, y = A.X_tr[:, 0], A.y_tr
        extra = [EXTREMO_H] if self.extremo == "com" else []
        b0, b1 = regressao_linear(np.r_[x, extra], np.r_[y, [1] * len(extra)])
        erros = ((b0 + b1 * x) >= 0.5).astype(int) != y
        return g.fig_reta(A, b0, b1, extra, erros)

    # ------------------------------------------------------------ 5 e 6 · modelo à mão
    @rx.var
    def b0_txt(self) -> str:
        return br(self.b0, 2)

    @rx.var
    def b1_txt(self) -> str:
        return br(self.b1, 2)

    @rx.var
    def manual(self) -> dict[str, str]:
        beta = np.array([self.b0, self.b1])
        p = prob(A.X_tr, beta)
        corte = -self.b0 / self.b1 if abs(self.b1) > 1e-9 else float("inf")
        return {
            "loss": br(log_loss(A.y_tr, p), 3),
            "acertos": f"{int(np.sum((p >= 0.5).astype(int) == A.y_tr))} de {len(A.y_tr)}",
            "corte": br(corte, 1) + " h" if np.isfinite(corte) else "—",
            "b1_sinal": _sinal(self.b1),
            "pior": br(float(perda_ponto(A.y_tr, p).max()), 2),
        }

    @rx.var
    def fig_sigmoide_manual(self) -> go.Figure:
        return g.fig_sigmoide(A, np.array([self.b0, self.b1]))

    @rx.var
    def fig_sigmoide_perda(self) -> go.Figure:
        return g.fig_sigmoide(A, np.array([self.b0, self.b1]), com_perda=True, altura=330)

    @rx.var
    def fig_barras_perda(self) -> go.Figure:
        return g.fig_perdas_barras(A, np.array([self.b0, self.b1]))

    # ------------------------------------------------------------ 7 · gradiente descendente
    @rx.var
    def gd(self) -> dict[str, str]:
        h = historico_1d(self.taxa)[self.iteracao]
        b = h["beta"]
        return {
            "b0": sig(float(b[0]), 3), "b1": sig(float(b[1]), 3), "custo": br(h["custo"], 4),
            "acc": pct(acuracia(A.y_tr, prob(A.X_tr, b)), 0),
            "acc_te": pct(acuracia(A.y_te, prob(A.X_te, b)), 0),
            "acc_ambos": f"{pct(acuracia(A.y_tr, prob(A.X_tr, b)), 0)} / {pct(acuracia(A.y_te, prob(A.X_te, b)), 0)}",
        }

    @rx.var
    def fig_gd_curva(self) -> go.Figure:
        return g.fig_sigmoide(A, historico_1d(self.taxa)[self.iteracao]["beta"], altura=340)

    @rx.var
    def fig_gd_custo(self) -> go.Figure:
        return g.fig_custo(historico_1d(self.taxa), self.iteracao, CUSTO_OTIMO_1D, altura=260)

    # ------------------------------------------------------------ 8 · lendo os coeficientes
    @rx.var
    def chances(self) -> dict[str, str]:
        b0, b1 = float(BETA_1D[0]), float(BETA_1D[1])
        z = b0 + b1 * self.horas
        z1 = z + b1
        return {
            "b0": br(b0, 2), "b1": br(b1, 2), "h": br(self.horas, 1), "h1": br(self.horas + 1, 1),
            "z": br(z, 2), "z1": br(z1, 2),
            "odds": sig(float(np.exp(z)), 3), "odds1": sig(float(np.exp(z1)), 3),
            "p": pct(float(sigmoide(z)), 1), "p1": pct(float(sigmoide(z1)), 1),
            "dp": br(100 * float(sigmoide(z1) - sigmoide(z)), 1),
            "fator": br(float(np.exp(b1)), 2),
        }

    @rx.var
    def horas_txt(self) -> str:
        return br(self.horas, 1) + " h"

    @rx.var
    def fig_logodds(self) -> go.Figure:
        return g.fig_logodds(BETA_1D, self.horas)

    @rx.var
    def fig_chances_p(self) -> go.Figure:
        return g.fig_sigmoide(A, BETA_1D, altura=280, marcas=[self.horas, self.horas + 1])

    # ------------------------------------------------------------ 9 · duas variáveis
    @rx.var
    def gd2(self) -> dict[str, str]:
        h = HIST_SPAM[self.iteracao]
        b = h["beta"]
        fronteira = (f"x₂ = {br(-b[0] / b[2], 1)} {_sinal(-b[1] / b[2])}·x₁" if abs(b[2]) > 1e-9
                     else "ainda não há: com β = 0, p = 0,5 em todo lugar")
        return {**_beta_txt(b), "custo": br(h["custo"], 4),
                "acc": pct(acuracia(S.y_tr, prob(S.X_tr, b)), 0), "fronteira": fronteira}

    @rx.var
    def fig_mapa_gd(self) -> go.Figure:
        return g.fig_mapa(S, HIST_SPAM[self.iteracao]["beta"], altura=400)

    @rx.var
    def fig_custo_spam(self) -> go.Figure:
        return g.fig_custo(HIST_SPAM, self.iteracao, altura=220)

    # ------------------------------------------------------------ 10 · resultado no teste
    @rx.var
    def resultado(self) -> dict[str, str]:
        p_tr = prob(S.X_tr, BETA_SPAM)
        return {
            **_matriz(confusao(S.y_te, P_TE_SPAM, 0.5)),
            "acc_tr": pct(acuracia(S.y_tr, p_tr), 0),
            "loss_tr": br(log_loss(S.y_tr, p_tr), 3),
            "loss_te": br(log_loss(S.y_te, P_TE_SPAM), 3),
            "base": pct(1 - S.y_te.mean(), 0),
            "diag": (f"Treino {pct(acuracia(S.y_tr, p_tr), 0)} × teste {pct(acuracia(S.y_te, P_TE_SPAM), 0)}: "
                     "o desempenho se mantém em e-mails que o modelo nunca viu. Sem sinal de overfitting."),
        }

    @rx.var
    def fig_mapa_teste(self) -> go.Figure:
        return g.fig_mapa(S, BETA_SPAM, treino="apagado", teste=True, marcar_erros=True)

    # ------------------------------------------------------------ 11 · limiar
    @rx.var
    def limiar_txt(self) -> str:
        return br(self.limiar, 2)

    @rx.var
    def com_limiar(self) -> dict[str, str]:
        c = confusao(S.y_te, P_TE_SPAM, self.limiar)
        if self.limiar < 0.4:
            rot, cor, txt = ("Desconfiado", "amber",
                             "Qualquer suspeita vira spam: quase nenhum spam escapa (recall alto), "
                             "mas e-mails bons vão para a lixeira.")
        elif self.limiar > 0.6:
            rot, cor, txt = ("Cauteloso", "blue",
                             "Só marca spam com muita certeza: quase nenhum alarme falso (precisão alta), "
                             "mas alguns spams passam.")
        else:
            rot, cor, txt = ("Equilibrado", "grass", "O padrão: classe 1 quando p ≥ 0,5.")
        return {**_matriz(c), "rotulo": rot, "cor": cor, "txt": txt, "z": br(logit(self.limiar), 2)}

    @rx.var
    def fig_mapa_limiar(self) -> go.Figure:
        return g.fig_mapa(S, BETA_SPAM, limiar=self.limiar, treino="nenhum", teste=True, marcar_erros=True,
                          altura=400)

    @rx.var
    def fig_limiar(self) -> go.Figure:
        return g.fig_limiar(S.y_te, P_TE_SPAM, self.limiar)

    # ------------------------------------------------------------ 12 · fronteira não linear
    @rx.var
    def qualidade(self) -> dict[str, str]:
        quad = self.feats_q == "quad"
        b = BETA_Q[self.feats_q]
        f = (lambda X: quadraticas(X, CENTRO_QUALIDADE)) if quad else (lambda X: X)
        acc_tr, acc_te = acuracia(Q.y_tr, prob(f(Q.X_tr), b)), acuracia(Q.y_te, prob(f(Q.X_te), b))
        return {
            "acc_tr": pct(acc_tr, 0), "acc_te": pct(acc_te, 0),
            "base": pct(1 - Q.y_te.mean(), 0),
            "rotulo": "Bom ajuste" if quad else "Underfitting",
            "cor": "grass" if quad else "red",
            "txt": ("Com as distâncias ao centro como features, z = 0 vira uma elipse em volta das peças boas."
                    if quad else
                    "Nenhuma reta separa um disco do anel em volta: o modelo erra mais do que chutar "
                    "sempre “reprovada”."),
        }

    @rx.var
    def fig_qualidade(self) -> go.Figure:
        quad = self.feats_q == "quad"
        return g.fig_mapa(Q, BETA_Q[self.feats_q], teste=True, marcar_erros=True,
                          centro_quad=CENTRO_QUALIDADE if quad else None)

    # ------------------------------------------------------------ 13 · previsão
    @rx.var
    def novo_x1_txt(self) -> str:
        return br(self.novo_x1, 1)

    @rx.var
    def novo_x2_txt(self) -> str:
        return br(self.novo_x2, 1) + "%"

    @rx.var
    def previsao(self) -> dict[str, str]:
        b = BETA_SPAM
        z = float(b[0] + b[1] * self.novo_x1 + b[2] * self.novo_x2)
        p = float(sigmoide(z))
        spam = p >= self.limiar
        return {
            "b0": br(float(b[0]), 2), "b1": br(float(b[1]), 3), "b2": br(float(b[2]), 3),
            "x1": br(self.novo_x1, 1), "x2": br(self.novo_x2, 1), "z": br(z, 2),
            "p": pct(p, 1), "limiar": br(self.limiar, 2),
            "classe": "SPAM" if spam else "NORMAL",
            "cor": "amber" if spam else "blue",
            "txt": (f"p = {pct(p, 1)} ≥ limiar {br(self.limiar, 2)}: vai para a pasta de spam."
                    if spam else f"p = {pct(p, 1)} < limiar {br(self.limiar, 2)}: fica na caixa de entrada."),
        }

    @rx.var
    def fig_previsao(self) -> go.Figure:
        return g.fig_mapa(S, BETA_SPAM, limiar=self.limiar, treino="apagado", novo=(self.novo_x1, self.novo_x2))
