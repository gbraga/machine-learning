"""Blocos visuais reutilizáveis: cards, quadro de fórmulas, tabelas, sidebar e navegação."""

from __future__ import annotations

import reflex as rx

from . import graficos as g
from .historia import LINHA_DO_TEMPO
from .state import ETAPAS, TOTAL, State

FONTE = "'Inter', system-ui, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, monospace"
VIOLETA = "#6d28d9"

# Cores do "quadro-negro": mesmas cores dos gráficos, em tons claros para fundo escuro
Q = {
    "y": "#e2e8f0",
    "yhat": "#c4b5fd",
    "b0": "#22d3ee",
    "b1": "#f472b6",
    "b2": "#fbbf24",
    "b3": "#86efac",
    "x": "#93c5fd",
    "err": "#fca5a5",
    "op": "#94a3b8",
    "sum": "#fde68a",
    "med": "#6ee7b7",
}


# --------------------------------------------------------------------------- #
# Blocos básicos
# --------------------------------------------------------------------------- #
def card(*children, **props) -> rx.Component:
    estilo = dict(
        bg="white",
        border="1px solid #ede9fe",
        border_radius="18px",
        padding="20px",
        box_shadow="0 12px 32px -16px rgba(76,29,149,.28)",
        width="100%",
    )
    estilo.update(props)
    return rx.box(*children, **estilo)


def md(texto: str, **props) -> rx.Component:
    return rx.markdown(texto, **props)


def ponto_chave(*children, titulo: str = "Ponto-chave", icone: str = "lightbulb", cor: str = VIOLETA) -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.icon(icone, size=18, color=cor),
            rx.text(titulo, size="2", weight="bold", color=cor, text_transform="uppercase", letter_spacing="0.08em"),
            align="center",
            spacing="2",
        ),
        rx.box(*children, margin_top="6px", font_size="15px", line_height="1.6"),
        border_left=f"5px solid {cor}",
        bg="linear-gradient(90deg, #f5f3ff 0%, #ffffff 100%)",
        padding="14px 16px",
        border_radius="0 14px 14px 0",
        width="100%",
    )


def formula(*partes, tamanho: str = "7", legenda: str | None = None) -> rx.Component:
    """Fórmula num 'quadro-negro'. Cada parte: texto ou (texto, cor)."""
    filhos = []
    for p in partes:
        txt, cor = p if isinstance(p, tuple) else (p, Q["y"])
        filhos.append(rx.text(txt, as_="span", color=cor))
    return rx.box(
        rx.text(*filhos, size=tamanho, weight="bold", font_family=FONTE, white_space="pre-wrap",
                text_align="center", letter_spacing="0.02em"),
        *([rx.text(legenda, size="2", color="#a5b4fc", text_align="center", margin_top="8px")] if legenda else []),
        bg="radial-gradient(circle at 30% 0%, #1e1b4b 0%, #0f172a 70%)",
        border="1px solid #312e81",
        border_radius="16px",
        padding="18px 20px",
        width="100%",
        box_shadow="inset 0 0 40px rgba(99,102,241,.15)",
    )


def chip(texto, cor: str, icone: str | None = None) -> rx.Component:
    return rx.badge(
        *([rx.icon(icone, size=14)] if icone else []),
        texto,
        color_scheme=cor,
        size="2",
        variant="soft",
        radius="full",
    )


def legenda_cor(cor: str, texto: str, forma: str = "50%") -> rx.Component:
    return rx.hstack(
        rx.box(width="12px", height="12px", bg=cor, border_radius=forma),
        rx.text(texto, size="2", color="#475569"),
        align="center",
        spacing="2",
    )


def metrica(rotulo: str, valor, cor: str = VIOLETA, ajuda: str | None = None, sufixo=None) -> rx.Component:
    return rx.box(
        rx.text(rotulo, size="1", weight="bold", color="#64748b", text_transform="uppercase", letter_spacing="0.06em"),
        rx.hstack(
            rx.text(valor, size="7", weight="bold", color=cor, font_family=MONO),
            *([rx.text(sufixo, size="2", color="#64748b")] if sufixo is not None else []),
            align="baseline",
            spacing="2",
        ),
        *([rx.text(ajuda, size="1", color="#94a3b8")] if ajuda else []),
        bg="white",
        border=f"1px solid {cor}33",
        border_top=f"4px solid {cor}",
        border_radius="14px",
        padding="12px 14px",
        width="100%",
    )


def passo_calculo(numero: str, titulo: str, *conteudo) -> rx.Component:
    return rx.hstack(
        rx.center(
            rx.text(numero, weight="bold", color="white"),
            min_width="30px",
            height="30px",
            border_radius="50%",
            bg=VIOLETA,
        ),
        rx.vstack(rx.text(titulo, weight="bold", size="3"), *conteudo, spacing="2", width="100%"),
        align="start",
        spacing="3",
        width="100%",
    )


def grafico(figura, altura: str = "420px") -> rx.Component:
    return rx.plotly(
        data=figura,
        use_resize_handler=True,
        config={"displaylogo": False, "responsive": True, "modeBarButtonsToRemove": ["lasso2d", "select2d"]},
        width="100%",
        height=altura,
    )


def tabela(colunas: list[tuple[str, str, str | None]], linhas, altura: str = "300px") -> rx.Component:
    """colunas: (título, chave, cor de destaque ou None)."""
    cab = rx.table.row(
        *[
            rx.table.column_header_cell(
                titulo,
                bg=(cor + "22") if cor else "#f8fafc",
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

    def linha(r):
        return rx.table.row(
            *[
                rx.table.cell(
                    r[chave],
                    font_family=MONO,
                    color=cor or "#0f172a",
                    bg=(cor + "0d") if cor else None,
                    white_space="nowrap",
                )
                for _, chave, cor in colunas
            ]
        )

    return rx.scroll_area(
        rx.table.root(
            rx.table.header(cab),
            rx.table.body(rx.foreach(linhas, linha)),
            size="1",
            variant="surface",
            width="100%",
        ),
        type="auto",
        scrollbars="vertical",
        style={"max_height": altura},
    )


def slider_param(rotulo: str, simbolo: str, cor_radix: str, cor_hex: str, valor_txt, valor, faixa, evento) -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.text(simbolo, weight="bold", size="5", color=cor_hex, font_family=MONO),
            rx.text(rotulo, size="2", color="#64748b"),
            rx.spacer(),
            rx.text(valor_txt, weight="bold", size="5", color=cor_hex, font_family=MONO),
            align="center",
            width="100%",
        ),
        rx.slider(
            value=[valor],
            min=faixa[0],
            max=faixa[1],
            step=faixa[2],
            on_change=evento,
            color_scheme=cor_radix,
            size="3",
            margin_top="8px",
        ),
        width="100%",
        padding="12px 14px",
        border_radius="14px",
        border=f"1px solid {cor_hex}44",
        bg=f"{cor_hex}0a",
    )


# --------------------------------------------------------------------------- #
# Estrutura da etapa
# --------------------------------------------------------------------------- #
def etapa(numero: int, titulo: str, subtitulo: str, esquerda: list, direita: list) -> rx.Component:
    _, icone = ETAPAS[numero]
    return rx.vstack(
        rx.hstack(
            rx.center(
                rx.icon(icone, size=26, color="white"),
                width="52px",
                height="52px",
                border_radius="16px",
                bg=f"linear-gradient(135deg, {VIOLETA}, #2563eb)",
                box_shadow="0 10px 24px -10px rgba(109,40,217,.8)",
                flex_shrink="0",
            ),
            rx.vstack(
                rx.text(f"ETAPA {numero + 1} DE {TOTAL}", size="1", weight="bold", color=VIOLETA, letter_spacing="0.12em"),
                rx.heading(titulo, size="8", weight="bold", color="#1e1b4b", line_height="1.1"),
                spacing="1",
            ),
            align="center",
            spacing="4",
        ),
        rx.text(subtitulo, size="4", color="#475569", max_width="900px"),
        rx.flex(
            rx.vstack(*esquerda, spacing="4", width=["100%", "100%", "100%", "42%"], flex_shrink="0"),
            rx.vstack(*direita, spacing="4", width=["100%", "100%", "100%", "58%"], min_width="0"),
            direction=rx.breakpoints(initial="column", lg="row"),
            gap="24px",
            width="100%",
            align="start",
        ),
        spacing="4",
        width="100%",
        class_name="entrada-etapa",
    )


# --------------------------------------------------------------------------- #
# Cabeçalho, trilha de etapas e navegação
# --------------------------------------------------------------------------- #
def cabecalho() -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.tooltip(
                rx.icon_button(
                    rx.cond(State.sidebar_aberta, rx.icon("panel-left-close"), rx.icon("history")),
                    on_click=State.alternar_sidebar,
                    variant="soft",
                    color_scheme="gray",
                    size="3",
                    radius="full",
                    style={"background": "rgba(255,255,255,.15)", "color": "white"},
                ),
                content="Mostrar/ocultar a história do algoritmo",
            ),
            rx.vstack(
                rx.text("MACHINE LEARNING · SUPERVISIONADO · REGRESSÃO", size="1", weight="bold",
                        color="#c4b5fd", letter_spacing="0.14em"),
                rx.heading("Regressão Linear e Polinomial", size="7", color="white", weight="bold"),
                spacing="0",
            ),
            rx.spacer(),
            rx.vstack(
                rx.text(State.progresso.to_string() + "% concluído", size="2", color="#ddd6fe", weight="medium"),
                rx.progress(value=State.progresso, width="180px", color_scheme="violet", size="2"),
                align="end",
                spacing="1",
                display=["none", "none", "flex"],
            ),
            align="center",
            spacing="4",
            width="100%",
        ),
        bg=f"linear-gradient(120deg, #2e1065 0%, {VIOLETA} 55%, #2563eb 100%)",
        padding="18px 28px",
        box_shadow="0 8px 30px -12px rgba(46,16,101,.6)",
    )


def trilha() -> rx.Component:
    itens = []
    for i, (nome, icone) in enumerate(ETAPAS):
        ativo = State.passo == i
        feito = State.passo > i
        itens.append(
            rx.hstack(
                rx.center(
                    rx.cond(feito, rx.icon("check", size=14), rx.text(str(i + 1), size="1", weight="bold")),
                    width="24px",
                    height="24px",
                    border_radius="50%",
                    bg=rx.cond(ativo, "white", rx.cond(feito, VIOLETA, "#e2e8f0")),
                    color=rx.cond(ativo, VIOLETA, rx.cond(feito, "white", "#64748b")),
                    flex_shrink="0",
                ),
                rx.text(nome, size="2", weight=rx.cond(ativo, "bold", "medium"), white_space="nowrap"),
                on_click=State.ir_para(i),
                cursor="pointer",
                padding="6px 12px 6px 6px",
                border_radius="999px",
                bg=rx.cond(ativo, VIOLETA, rx.cond(feito, "#ede9fe", "white")),
                color=rx.cond(ativo, "white", rx.cond(feito, "#4c1d95", "#64748b")),
                border=rx.cond(ativo, f"1px solid {VIOLETA}", "1px solid #e2e8f0"),
                box_shadow=rx.cond(ativo, "0 6px 16px -6px rgba(109,40,217,.7)", "none"),
                transition="all .2s",
                _hover={"transform": "translateY(-1px)", "border_color": VIOLETA},
                align="center",
                spacing="2",
                flex_shrink="0",
            )
        )
    return rx.scroll_area(
        rx.hstack(*itens, spacing="2", padding="12px 28px"),
        type="hover",
        scrollbars="horizontal",
        height="62px",
        flex_shrink="0",
        position="sticky",
        top="0",
        z_index="6",
        bg="rgba(255,255,255,.85)",
        border_bottom="1px solid #ede9fe",
        style={"backdrop_filter": "blur(8px)"},
    )


def _tecla(t: str) -> rx.Component:
    return rx.text(t, size="1", weight="bold", padding="0 6px", border="1px solid #cbd5e1",
                   border_bottom_width="3px", border_radius="6px", color="#475569", bg="white")


def navegacao() -> rx.Component:
    return rx.hstack(
        rx.button(
            rx.icon("chevron-left"),
            "Voltar",
            id="btn-anterior",
            on_click=State.anterior,
            disabled=State.eh_primeiro,
            variant="soft",
            size="3",
            radius="full",
        ),
        rx.spacer(),
        rx.vstack(
            rx.text(State.titulo_passo, weight="bold", color="#1e1b4b"),
            rx.hstack(_tecla("←"), _tecla("→"), rx.text("para navegar", size="1", color="#94a3b8"),
                      align="center", spacing="1"),
            align="center",
            spacing="0",
        ),
        rx.spacer(),
        rx.button(
            rx.cond(State.eh_ultimo, "Fim", "Avançar"),
            rx.icon("chevron-right"),
            id="btn-proxima",
            on_click=State.proxima,
            disabled=State.eh_ultimo,
            size="3",
            radius="full",
            style={"background": f"linear-gradient(120deg, {VIOLETA}, #2563eb)"},
        ),
        position="sticky",
        bottom="0",
        width="100%",
        padding="12px 28px",
        bg="rgba(255,255,255,.85)",
        border_top="1px solid #ede9fe",
        style={"backdrop_filter": "blur(10px)"},
        align="center",
        z_index="5",
    )


# --------------------------------------------------------------------------- #
# Sidebar: a história do algoritmo
# --------------------------------------------------------------------------- #
def _evento_historia(ev: dict) -> rx.Component:
    return rx.hstack(
        rx.vstack(
            rx.box(width="14px", height="14px", border_radius="50%", bg="#a78bfa",
                   border="3px solid #1e1b4b", box_shadow="0 0 0 2px #a78bfa", flex_shrink="0"),
            rx.box(width="2px", flex="1", bg="linear-gradient(#a78bfa, #4338ca55)"),
            align="center",
            spacing="0",
            align_self="stretch",
            padding_top="4px",
        ),
        rx.vstack(
            rx.hstack(
                rx.badge(ev["ano"], color_scheme="violet", variant="solid", size="2", radius="full"),
                rx.text(ev["autor"], size="2", weight="bold", color="#e0e7ff"),
                align="center",
                spacing="2",
                wrap="wrap",
            ),
            rx.text(ev["titulo"], size="3", weight="bold", color="white"),
            rx.text(ev["texto"], size="2", color="#c7d2fe", line_height="1.55"),
            rx.vstack(
                *[
                    rx.link(
                        rx.hstack(rx.icon("external-link", size=13), rx.text(rotulo, size="1"), align="center", spacing="1"),
                        href=url,
                        is_external=True,
                        color="#fbbf24",
                        _hover={"color": "#fde68a"},
                    )
                    for rotulo, url in ev["links"]
                ],
                spacing="1",
            ),
            spacing="2",
            padding_bottom="22px",
            width="100%",
        ),
        spacing="3",
        align="start",
        width="100%",
    )


def sidebar() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.icon("book-open", color="#fbbf24", size=22),
                rx.heading("A história do algoritmo", size="5", color="white"),
                rx.spacer(),
                rx.icon_button(rx.icon("x", size=16), on_click=State.alternar_sidebar, variant="ghost",
                               color_scheme="gray", size="1", style={"color": "#c7d2fe"}),
                align="center",
                width="100%",
            ),
            rx.text(
                "Mais de 200 anos entre a órbita dos cometas e os modelos de IA atuais.",
                size="2",
                color="#a5b4fc",
                font_style="italic",
            ),
            rx.divider(color="#312e81", margin_y="8px"),
            *[_evento_historia(ev) for ev in LINHA_DO_TEMPO],
            spacing="3",
            padding="22px 20px",
        ),
        width=["100vw", "340px", "380px"],
        min_width=["100vw", "340px", "380px"],
        height="100vh",
        overflow_y="auto",
        bg="linear-gradient(180deg, #1e1b4b 0%, #0f172a 100%)",
        border_right="1px solid #312e81",
        position=["fixed", "sticky"],
        top="0",
        left="0",
        z_index="20",
        class_name="sidebar-entrada",
    )


# Atalhos de teclado (← →) sem interferir em sliders e campos de texto.
SCRIPT_TECLADO = """
if (!window.__navRegressao) {
  window.__navRegressao = true;
  document.addEventListener('keydown', (e) => {
    const t = e.target;
    if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.getAttribute('role') === 'slider')) return;
    if (e.key === 'ArrowRight') document.getElementById('btn-proxima')?.click();
    if (e.key === 'ArrowLeft') document.getElementById('btn-anterior')?.click();
  });
}
"""

CORES = {"treino": g.TREINO, "teste": g.TESTE, "modelo": g.MODELO, "residuo": g.RESIDUO, "media": g.MEDIA}
