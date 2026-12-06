"""Estado do exemplo. Navegação, sidebar e animação vêm de EstadoAula."""

from __future__ import annotations

from functools import lru_cache
from typing import ClassVar

import plotly.graph_objects as go
import reflex as rx

from ml_didatico import EstadoAula, br, sig

from . import graficos as g
from .algoritmo import CONJUNTOS, gradiente, mse

TAXA = 0.1


@lru_cache(maxsize=8)
def historico(conjunto: str) -> list[dict[str, float]]:
    """Cache por argumento EXPLÍCITO: o Reflex rastreia dependências só dentro do @rx.var."""
    return gradiente(CONJUNTOS[conjunto]["y"], TAXA, State.ITER_MAX)


class State(EstadoAula, rx.State):
    ITER_MAX: ClassVar[int] = 30

    conjunto: str = "entregas"
    c: float = 20.0

    @rx.event
    def set_conjunto(self, v: str | list[str]):
        self.conjunto = v[0] if isinstance(v, list) else v
        self.iteracao = 0

    @rx.event
    def set_c(self, v: list[float]):  # sem throttle: perderia o último valor do arraste
        self.c = float(v[0])

    @rx.event
    def revelar_otimo(self):
        self.c = float(CONJUNTOS[self.conjunto]["y"].mean())

    # ------------------------------------------------------------ dados
    @rx.var
    def unidade(self) -> str:
        return CONJUNTOS[self.conjunto]["unidade"]

    @rx.var
    def tabela_dados(self) -> list[dict[str, str]]:
        y = CONJUNTOS[self.conjunto]["y"]
        return [{"i": str(i + 1), "y": br(v, 1)} for i, v in enumerate(y)]

    @rx.var
    def fig_dados(self) -> go.Figure:
        d = CONJUNTOS[self.conjunto]
        return g.fig_dados(d["y"], d["unidade"])

    # ------------------------------------------------------------ modelo manual
    @rx.var
    def faixa_c(self) -> list[float]:
        y = CONJUNTOS[self.conjunto]["y"]
        return [float(y.min() - 10), float(y.max() + 10)]

    @rx.var
    def c_txt(self) -> str:
        return br(self.c, 1)

    @rx.var
    def mse_txt(self) -> str:
        return br(mse(CONJUNTOS[self.conjunto]["y"], self.c), 2)

    @rx.var
    def fig_modelo(self) -> go.Figure:
        d = CONJUNTOS[self.conjunto]
        return g.fig_modelo(d["y"], self.c, d["unidade"])

    # ------------------------------------------------------------ treino iterativo
    @rx.var
    def gd(self) -> dict[str, str]:
        h = historico(self.conjunto)[self.iteracao]
        return {"c": sig(h["c"], 4), "custo": sig(h["custo"], 4), "grad": sig(h["grad"], 3)}

    @rx.var
    def fig_custo(self) -> go.Figure:
        return g.fig_custo(historico(self.conjunto), self.iteracao)

    @rx.var
    def fig_gd(self) -> go.Figure:
        d = CONJUNTOS[self.conjunto]
        return g.fig_modelo(d["y"], historico(self.conjunto)[self.iteracao]["c"], d["unidade"])

    # ------------------------------------------------------------ resultado
    @rx.var
    def resultado(self) -> dict[str, str]:
        y = CONJUNTOS[self.conjunto]["y"]
        m = mse(y, float(y.mean()))
        rmse = m**0.5
        ok = rmse < 0.2 * abs(float(y.mean()))
        return {
            "media": br(float(y.mean()), 2),
            "rmse": br(rmse, 2),
            "rotulo": "Baseline razoável" if ok else "Baseline fraco",
            "cor": "grass" if ok else "amber",
            "txt": (
                "O erro típico é pequeno perto da média: um modelo complexo precisa superar isso."
                if ok
                else "O erro típico é grande: há variação que só um modelo com entradas consegue explicar."
            ),
        }
