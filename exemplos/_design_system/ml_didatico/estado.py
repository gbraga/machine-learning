"""Estado base de toda aula: navegação entre etapas, sidebar e animação de iterações.

Uso (no state.py do exemplo):

    class State(EstadoAula, rx.State):
        TOTAL_ETAPAS: ClassVar[int] = 13   # preenchido automaticamente por criar_app
        ITER_MAX: ClassVar[int] = 40       # só se usar player_iteracoes
        ... vars e @rx.var do algoritmo ...

`EstadoAula` é um *mixin* do Reflex: suas vars e eventos são copiados para a
classe State do exemplo, então tudo vive num único estado.
"""

from __future__ import annotations

import asyncio
from typing import ClassVar

import reflex as rx

TOPO_JS = "document.getElementById('conteudo-aula')?.scrollTo({top: 0, behavior: 'smooth'})"
RESIZE_JS = "setTimeout(() => window.dispatchEvent(new Event('resize')), 60)"


class EstadoAula(rx.State, mixin=True):
    # Constantes de classe: leia sempre como self.X (não type(self).X). Em eventos
    # background, self é um StateProxy e type(self) não enxerga estes atributos.
    TOTAL_ETAPAS: ClassVar[int] = 1
    ITER_MAX: ClassVar[int] = 50
    VELOCIDADE_ANIMACAO: ClassVar[float] = 0.18  # segundos entre quadros

    passo: int = 0
    sidebar_aberta: bool = True
    iteracao: int = 0
    animando: bool = False

    # ----------------------------------------------------------- navegação
    @rx.event
    def ir_para(self, i: int):
        self.passo = max(0, min(self.TOTAL_ETAPAS - 1, i))
        return rx.call_script(TOPO_JS)

    @rx.event
    def proxima(self):
        self.passo = min(self.TOTAL_ETAPAS - 1, self.passo + 1)
        return rx.call_script(TOPO_JS)

    @rx.event
    def anterior(self):
        self.passo = max(0, self.passo - 1)
        return rx.call_script(TOPO_JS)

    @rx.event
    def alternar_sidebar(self):
        self.sidebar_aberta = not self.sidebar_aberta
        # o Plotly só se redimensiona com o resize da janela
        return rx.call_script(RESIZE_JS)

    @rx.var
    def progresso(self) -> int:
        return round(100 * (self.passo + 1) / self.TOTAL_ETAPAS)

    @rx.var
    def eh_primeiro(self) -> bool:
        return self.passo == 0

    @rx.var
    def eh_ultimo(self) -> bool:
        return self.passo >= self.TOTAL_ETAPAS - 1

    # ----------------------------------------------------------- iterações
    @rx.event
    def set_iteracao(self, v: list[float]):
        self.iteracao = int(v[0])

    @rx.event
    def ir_iter_zero(self):
        self.iteracao = 0
        self.animando = False

    @rx.event
    def avancar_iter(self, n: int):
        self.iteracao = max(0, min(self.ITER_MAX, self.iteracao + n))

    @rx.event(background=True)
    async def animar(self):
        """Alterna play/pause; avança uma iteração por quadro até ITER_MAX."""
        async with self:
            if self.animando:
                self.animando = False
                return
            self.animando = True
            if self.iteracao >= self.ITER_MAX:
                self.iteracao = 0
        while True:
            await asyncio.sleep(self.VELOCIDADE_ANIMACAO)
            async with self:
                if not self.animando or self.iteracao >= self.ITER_MAX:
                    self.animando = False
                    return
                self.iteracao += 1
