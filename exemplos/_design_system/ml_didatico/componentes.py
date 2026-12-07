"""Componentes de conteúdo: os blocos usados dentro das etapas.

Todos aceitam Vars do Reflex onde faz sentido (valores dinâmicos) e textos fixos.
Catálogo e exemplos de uso: ../README.md.
"""

from __future__ import annotations

from collections.abc import Sequence

import reflex as rx

from .tokens import (
    BORDA,
    COR,
    FONTE,
    MONO,
    PRIMARIA,
    PRIMARIA_FUNDO,
    QUADRO,
    QUADRO_BORDA,
    QUADRO_FUNDO,
    RAIO_CARD,
    RAIO_MEDIO,
    SOMBRA_CARD,
    SUPERFICIE_NEUTRA,
    TABELA_DESTAQUE_CABECALHO,
    TABELA_DESTAQUE_CELULA,
    TEXTO,
    TEXTO_APAGADO,
    TEXTO_SECUNDARIO,
    TEXTO_SUAVE,
    TITULO,
)


# --------------------------------------------------------------------------- #
# Superfícies e texto
# --------------------------------------------------------------------------- #
def card(*children, **props) -> rx.Component:
    """Superfície branca padrão. Qualquer prop de estilo sobrescreve o padrão."""
    estilo = dict(
        bg="white",
        border=f"1px solid {BORDA}",
        border_radius=RAIO_CARD,
        padding="20px",
        box_shadow=SOMBRA_CARD,
        width="100%",
    )
    estilo.update(props)
    return rx.box(*children, **estilo)


def card_grafico(figura, altura: str = "420px", titulo: str | None = None, cor_titulo: str = TITULO) -> rx.Component:
    """Card com um gráfico Plotly (padding reduzido)."""
    return card(
        *([rx.text(titulo, weight="bold", size="2", color=cor_titulo)] if titulo else []),
        grafico(figura, altura),
        padding="10px",
    )


def md(texto: str, **props) -> rx.Component:
    """Markdown (negrito, itálico, listas). Não use HTML cru: ele não é renderizado."""
    return rx.markdown(texto, **props)


def titulo_secao(texto: str, icone: str | None = None, cor: str = PRIMARIA) -> rx.Component:
    return rx.hstack(
        *([rx.icon(icone, color=cor, size=20)] if icone else []),
        rx.text(texto, weight="bold", size="4", color=TITULO),
        align="center",
        spacing="2",
    )


def texto_colorido(*partes, tamanho: str = "3") -> rx.Component:
    """Parágrafo com trechos coloridos: partes = texto ou (texto, cor)."""
    filhos = []
    for p in partes:
        if isinstance(p, tuple):
            filhos.append(rx.text(p[0], as_="span", color=p[1], weight="bold"))
        else:
            filhos.append(rx.text(p, as_="span"))
    return rx.text(*filhos, size=tamanho)


# --------------------------------------------------------------------------- #
# Destaques pedagógicos
# --------------------------------------------------------------------------- #
def ponto_chave(*children, titulo: str = "Ponto-chave", icone: str = "lightbulb", cor: str = PRIMARIA) -> rx.Component:
    """A ideia mais importante da etapa. Use pelo menos um por etapa."""
    return rx.box(
        rx.hstack(
            rx.icon(icone, size=18, color=cor),
            rx.text(titulo, size="2", weight="bold", color=cor, text_transform="uppercase", letter_spacing="0.08em"),
            align="center",
            spacing="2",
        ),
        rx.box(*children, margin_top="6px", font_size="15px", line_height="1.6"),
        border_left=f"5px solid {cor}",
        bg=f"linear-gradient(90deg, {PRIMARIA_FUNDO} 0%, #ffffff 100%)",
        padding="14px 16px",
        border_radius=f"0 {RAIO_MEDIO} {RAIO_MEDIO} 0",
        width="100%",
    )


def aviso(texto, cor: str = "orange", icone: str = "triangle-alert", tamanho: str = "2") -> rx.Component:
    """Callout: 'red' = erro/perigo, 'orange' = cuidado, 'amber' = contexto/cenário, 'blue' = info."""
    return rx.callout(texto, icon=icone, color_scheme=cor, size=tamanho, width="100%")


def banner_cenario(texto: str, icone: str = "map-pin") -> rx.Component:
    """Anuncia uma troca de cenário/dataset no meio da aula."""
    return aviso(texto, cor="amber", icone=icone)


def formula(*partes, tamanho: str = "7", legenda: str | None = None) -> rx.Component:
    """Fórmula num 'quadro-negro'.

    partes: texto (ou Var) ou (texto, cor). Use as cores de tokens.QUADRO para que
    cada símbolo tenha a mesma cor do elemento correspondente nos gráficos.
    Use "\\n" para quebrar linha.
    """
    filhos = []
    for p in partes:
        txt, cor = p if isinstance(p, tuple) else (p, QUADRO["texto"])
        filhos.append(rx.text(txt, as_="span", color=cor))
    return rx.box(
        rx.text(*filhos, size=tamanho, weight="bold", font_family=FONTE, white_space="pre-wrap",
                text_align="center", letter_spacing="0.02em"),
        *([rx.text(legenda, size="2", color=QUADRO["legenda"], text_align="center", margin_top="8px")]
          if legenda else []),
        bg=QUADRO_FUNDO,
        border=f"1px solid {QUADRO_BORDA}",
        border_radius="16px",
        padding="18px 20px",
        width="100%",
        box_shadow="inset 0 0 40px rgba(99,102,241,.15)",
    )


def passo_calculo(numero: str | int, titulo: str, *conteudo) -> rx.Component:
    """Um passo numerado de uma derivação/cálculo (use em sequência dentro de um card)."""
    return rx.hstack(
        rx.center(rx.text(str(numero), weight="bold", color="white"),
                  min_width="30px", height="30px", border_radius="50%", bg=PRIMARIA),
        rx.vstack(rx.text(titulo, weight="bold", size="3"), *conteudo, spacing="2", width="100%"),
        align="start",
        spacing="3",
        width="100%",
    )


# --------------------------------------------------------------------------- #
# Rótulos, legendas e números
# --------------------------------------------------------------------------- #
def chip(texto, cor: str = "violet", icone: str | None = None) -> rx.Component:
    """Etiqueta arredondada. `cor` é um nome Radix (violet, amber, blue, red, green…)."""
    return rx.badge(*([rx.icon(icone, size=14)] if icone else []), texto,
                    color_scheme=cor, size="2", variant="soft", radius="full")


def legenda_cor(cor: str, texto: str, forma: str = "50%") -> rx.Component:
    """Legenda manual: bolinha (forma='50%') ou quadrado ('2px') + texto."""
    return rx.hstack(
        rx.box(width="12px", height="12px", bg=cor, border_radius=forma, flex_shrink="0"),
        rx.text(texto, size="2", color=TEXTO_SECUNDARIO),
        align="center",
        spacing="2",
    )


def legendas(*itens: tuple) -> rx.Component:
    """Linha de legendas: legendas((cor, texto), (cor, texto, '2px'), …)."""
    return rx.hstack(*[legenda_cor(*i) for i in itens], spacing="5", wrap="wrap")


def caixa_alta(texto: str) -> str:
    """Maiúsculas preservando letras gregas minúsculas (β₀ não pode virar Β₀, que parece "B₀").

    Por isso os rótulos são convertidos aqui, e não com CSS text-transform: uppercase.
    """
    return "".join(c if "\u03b1" <= c <= "\u03c9" else c.upper() for c in texto)


def metrica(rotulo: str, valor, cor: str = PRIMARIA, ajuda: str | None = None, sufixo=None,
            tamanho: str = "7") -> rx.Component:
    """Número em destaque com rótulo. Borda superior na cor semântica."""
    return rx.box(
        rx.text(caixa_alta(rotulo), size="1", weight="bold", color=TEXTO_SUAVE, letter_spacing="0.06em"),
        rx.hstack(
            rx.text(valor, size=tamanho, weight="bold", color=cor, font_family=MONO),
            *([rx.text(sufixo, size="2", color=TEXTO_SUAVE)] if sufixo is not None else []),
            align="baseline",
            spacing="2",
        ),
        *([rx.text(ajuda, size="1", color=TEXTO_APAGADO)] if ajuda else []),
        bg="white",
        border=f"1px solid {cor}33",
        border_top=f"4px solid {cor}",
        border_radius=RAIO_MEDIO,
        padding="12px 14px",
        width="100%",
    )


def grade(*filhos, colunas: int | str = 2, espaco: str = "3") -> rx.Component:
    """Grade de N colunas (métricas, cards pequenos)."""
    return rx.grid(*filhos, columns=str(colunas), spacing=espaco, width="100%")


def destaque_resultado(rotulo: str, valor, unidade: str | None = None, cor: str = COR["erro"]) -> rx.Component:
    """Resultado grande centralizado (ex.: 'PREVISÃO 548,4 R$ mil')."""
    return rx.center(
        rx.vstack(
            rx.text(caixa_alta(rotulo), size="1", weight="bold", color=TEXTO_SUAVE, letter_spacing="0.1em"),
            rx.hstack(
                rx.text(valor, size="8", weight="bold", color=cor, font_family=MONO),
                *([rx.text(unidade, size="3", color=TEXTO_SUAVE)] if unidade else []),
                align="baseline",
                spacing="2",
            ),
            align="center",
            spacing="0",
        ),
        padding="12px",
        margin_y="10px",
        border_radius=RAIO_MEDIO,
        bg=f"linear-gradient(135deg, #fef2f2, {PRIMARIA_FUNDO})",
        width="100%",
    )


def diagnostico(rotulo, texto, cor) -> rx.Component:
    """Selo + explicação (ex.: Underfitting / Bom ajuste / Overfitting). Aceita Vars."""
    return rx.box(
        rx.badge(rotulo, color_scheme=cor, size="3", variant="solid", radius="full"),
        rx.text(texto, size="3", margin_top="8px"),
        padding="14px",
        border_radius=RAIO_MEDIO,
        border="2px dashed #ddd6fe",
        width="100%",
    )


# --------------------------------------------------------------------------- #
# Diagramas simples
# --------------------------------------------------------------------------- #
def caixa_fluxo(titulo: str, valor: str, icone: str, cor: str) -> rx.Component:
    return rx.vstack(
        rx.center(rx.icon(icone, size=30, color="white"), width="64px", height="64px",
                  border_radius="20px", bg=cor, box_shadow=f"0 12px 24px -10px {cor}"),
        rx.text(titulo, size="2", weight="bold", color=TEXTO_SUAVE, text_transform="uppercase"),
        rx.text(valor, size="4", weight="bold", color=TEXTO, font_family=MONO, text_align="center",
                white_space="pre-line"),
        align="center",
        spacing="2",
        flex="1",
    )


def fluxo(*caixas: tuple[str, str, str, str], titulo: str = "A ideia em uma imagem") -> rx.Component:
    """Diagrama entrada → modelo → saída. caixas: (titulo, valor, icone, cor)."""
    filhos: list[rx.Component] = []
    for i, c in enumerate(caixas):
        if i:
            filhos.append(rx.icon("arrow-right", size=30, color="#c4b5fd", flex_shrink="0"))
        filhos.append(caixa_fluxo(*c))
    return card(
        rx.text(titulo, weight="bold", size="4", color=TITULO, margin_bottom="16px"),
        rx.hstack(*filhos, align="center", width="100%", spacing="2"),
    )


# --------------------------------------------------------------------------- #
# Dados
# --------------------------------------------------------------------------- #
def grafico(figura, altura: str = "420px") -> rx.Component:
    """Plotly responsivo, sem logo e sem ferramentas de seleção."""
    return rx.plotly(
        data=figura,
        use_resize_handler=True,
        config={"displaylogo": False, "responsive": True, "modeBarButtonsToRemove": ["lasso2d", "select2d"]},
        width="100%",
        height=altura,
    )


def tabela(colunas: Sequence[tuple[str, str, str | None]], linhas, altura: str = "300px") -> rx.Component:
    """Tabela com cabeçalho fixo e rolagem.

    colunas: (título, chave no dict da linha, cor semântica ou None).
    linhas: Var list[dict[str, str]] (formate os números no estado, com `br`).
    """
    cab = rx.table.row(
        *[
            rx.table.column_header_cell(
                titulo,
                bg=(cor + TABELA_DESTAQUE_CABECALHO) if cor else SUPERFICIE_NEUTRA,
                color=cor or "#334155",
                font_weight="700",
                white_space="nowrap",
                position="sticky",
                top="0",
                z_index="1",
            )
            for titulo, _, cor in colunas
        ]
    )

    def _linha(r):
        return rx.table.row(
            *[
                rx.table.cell(r[chave], font_family=MONO, color=cor or TEXTO,
                              bg=(cor + TABELA_DESTAQUE_CELULA) if cor else None, white_space="nowrap")
                for _, chave, cor in colunas
            ]
        )

    return rx.scroll_area(
        rx.table.root(rx.table.header(cab), rx.table.body(rx.foreach(linhas, _linha)),
                      size="1", variant="surface", width="100%"),
        type="auto",
        scrollbars="vertical",
        style={"max_height": altura},
    )


# --------------------------------------------------------------------------- #
# Controles
# --------------------------------------------------------------------------- #
def slider_param(simbolo: str, rotulo: str, valor, valor_txt, evento, minimo, maximo, passo,
                 indice_cor: int = 0) -> rx.Component:
    """Slider de um parâmetro do modelo, na cor do parâmetro (tokens.PARAMETROS[indice_cor]).

    `evento` recebe list[float]: def set_b0(self, v: list[float]): self.b0 = v[0].
    NÃO use throttle/debounce no handler: o último valor do arraste pode ser descartado.
    """
    from .tokens import PARAMETROS, PARAMETROS_RADIX

    cor_hex = PARAMETROS[indice_cor % len(PARAMETROS)]
    cor_radix = PARAMETROS_RADIX[indice_cor % len(PARAMETROS_RADIX)]
    return rx.box(
        rx.hstack(
            rx.text(simbolo, weight="bold", size="5", color=cor_hex, font_family=MONO),
            rx.text(rotulo, size="2", color=TEXTO_SUAVE),
            rx.spacer(),
            rx.text(valor_txt, weight="bold", size="5", color=cor_hex, font_family=MONO),
            align="center",
            width="100%",
        ),
        rx.slider(value=[valor], min=minimo, max=maximo, step=passo, on_change=evento,
                  color_scheme=cor_radix, size="3", margin_top="8px"),
        width="100%",
        padding="12px 14px",
        border_radius=RAIO_MEDIO,
        border=f"1px solid {cor_hex}44",
        bg=f"{cor_hex}0a",
    )


def slider_rotulado(rotulo: str, valor, evento, minimo, maximo, passo=1, valor_txt=None,
                    extremos: tuple[str, str] | None = None) -> rx.Component:
    """Slider genérico (hiperparâmetro: grau, k, profundidade…), com valor grande à direita."""
    return card(
        rx.hstack(
            rx.text(rotulo, weight="bold", size="3"),
            rx.spacer(),
            rx.text(valor_txt if valor_txt is not None else valor, size="8", weight="bold", color=PRIMARIA,
                    font_family=MONO),
            align="center",
            width="100%",
        ),
        rx.slider(value=[valor], min=minimo, max=maximo, step=passo, on_change=evento, size="3"),
        *([rx.hstack(rx.text(extremos[0], size="1", color=TEXTO_APAGADO), rx.spacer(),
                     rx.text(extremos[1], size="1", color=TEXTO_APAGADO), width="100%")] if extremos else []),
    )


def seletor(opcoes: Sequence[tuple[str, str]], valor, evento, rotulo: str | None = None,
            tamanho: str = "2") -> rx.Component:
    """Controle segmentado. opcoes: (rótulo visível, valor). `evento` recebe str."""
    return rx.vstack(
        *([rx.text(rotulo, weight="bold", size="2")] if rotulo else []),
        rx.segmented_control.root(
            *[rx.segmented_control.item(r, value=v) for r, v in opcoes],
            value=valor,
            on_change=evento,
            size=tamanho,
            width="100%",
        ),
        spacing="2",
        width="100%",
    )


def player_iteracoes(estado, rotulo: str = "Iteração") -> rx.Component:
    """Controles de algoritmos iterativos: slider + ⏮ +1 +10 ▶ Animar.

    `estado` é a classe State do exemplo (herda EstadoAula), que fornece
    iteracao, ITER_MAX, set_iteracao, ir_iter_zero, avancar_iter, animar, animando.
    """
    return rx.vstack(
        rx.hstack(
            rx.text(rotulo, weight="bold", size="2"),
            rx.spacer(),
            rx.text(estado.iteracao.to_string() + f" / {estado.ITER_MAX}", weight="bold",
                    font_family=MONO, color=PRIMARIA),
            width="100%",
        ),
        rx.slider(value=[estado.iteracao], min=0, max=estado.ITER_MAX, step=1,
                  on_change=estado.set_iteracao, size="3"),
        rx.hstack(
            rx.button(rx.icon("skip-back", size=16), on_click=estado.ir_iter_zero, variant="soft", size="2"),
            rx.button("+1", on_click=estado.avancar_iter(1), variant="soft", size="2"),
            rx.button("+10", on_click=estado.avancar_iter(10), variant="soft", size="2"),
            rx.button(
                rx.cond(estado.animando, rx.icon("pause", size=16), rx.icon("play", size=16)),
                rx.cond(estado.animando, "Pausar", "Animar"),
                on_click=estado.animar,
                size="2",
                flex="1",
            ),
            spacing="2",
            width="100%",
        ),
        spacing="2",
        width="100%",
    )


# --------------------------------------------------------------------------- #
# Fechamento
# --------------------------------------------------------------------------- #
def cartao_resumo(icone: str, cor: str, titulo: str, texto: str) -> rx.Component:
    """Card do resumo final (ícone colorido + markdown)."""
    return card(
        rx.hstack(
            rx.center(rx.icon(icone, color="white", size=18), width="36px", height="36px",
                      border_radius="12px", bg=cor),
            rx.text(titulo, weight="bold", size="4", color=TITULO),
            align="center",
            spacing="3",
        ),
        md(texto),
        padding="16px",
    )


def cartao_codigo(codigo: str, titulo: str = "O mesmo, em scikit-learn", linguagem: str = "python") -> rx.Component:
    """Bloco de código com rolagem horizontal (sem quebra automática, que embaralha os tokens)."""
    return card(
        titulo_secao(titulo, "code"),
        rx.box(rx.code_block(codigo, language=linguagem, show_line_numbers=True, font_size="13px"),
               overflow_x="auto", width="100%"),
    )


__all__ = [
    "aviso", "banner_cenario", "caixa_alta", "caixa_fluxo", "card", "card_grafico", "cartao_codigo", "cartao_resumo",
    "chip", "destaque_resultado", "diagnostico", "fluxo", "formula", "grade", "grafico", "legenda_cor",
    "legendas", "md", "metrica", "passo_calculo", "player_iteracoes", "ponto_chave", "seletor",
    "slider_param", "slider_rotulado", "tabela", "texto_colorido", "titulo_secao",
]
