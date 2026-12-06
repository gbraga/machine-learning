"""Esqueleto da aula: sidebar de história, cabeçalho, trilha de etapas, conteúdo e navegação.

    ┌──────────────┬──────────────────────────────────────────────────┐
    │              │ CABEÇALHO  trilha do mapa · título · progresso   │
    │  HISTÓRIA    ├──────────────────────────────────────────────────┤
    │  (toggle)    │ (1) (2) (3) …  trilha de etapas clicável         │
    │              ├──────────────────────────────────────────────────┤
    │  linha do    │ ÍCONE  ETAPA n DE N · Título                     │
    │  tempo com   │ subtítulo                                        │
    │  autores e   │ ┌─ explicação (42%) ─┐ ┌─ visual (58%) ─────────┐│
    │  links       │ │ fórmula, texto,    │ │ gráficos, tabelas      ││
    │              │ │ controles, ponto-  │ │                        ││
    │              │ │ chave              │ │                        ││
    │              ├──────────────────────────────────────────────────┤
    │              │ ◀ Voltar      título da etapa  ← →     Avançar ▶ │
    └──────────────┴──────────────────────────────────────────────────┘
"""

from __future__ import annotations

import reflex as rx

from .aula import Aula, Etapa, Marco
from .tokens import (
    BORDA,
    BORDA_NEUTRA,
    FONTE,
    FONTES_URL,
    GRADIENTE_BOTAO,
    GRADIENTE_CABECALHO,
    GRADIENTE_ICONE,
    GRADIENTE_PAGINA,
    PRIMARIA,
    PRIMARIA_CLARA,
    SIDEBAR_BORDA,
    SIDEBAR_FUNDO,
    SIDEBAR_LINK,
    SIDEBAR_LINK_HOVER,
    SIDEBAR_MARCO,
    SIDEBAR_SUAVE,
    SIDEBAR_TEXTO,
    SIDEBAR_TITULO,
    SOMBRA_CABECALHO,
    SOMBRA_DESTAQUE,
    TEXTO_APAGADO,
    TEXTO_SECUNDARIO,
    TEXTO_SUAVE,
    TITULO,
)

CSS = """
@keyframes ds-entrar { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: none; } }
@keyframes ds-deslizar { from { opacity: 0; transform: translateX(-24px); } to { opacity: 1; transform: none; } }
.ds-etapa { animation: ds-entrar .45s cubic-bezier(.2,.8,.2,1); }
.ds-sidebar { animation: ds-deslizar .35s ease-out; }
.ds-sidebar::-webkit-scrollbar { width: 8px; }
.ds-sidebar::-webkit-scrollbar-thumb { background: #4338ca; border-radius: 8px; }
@media (prefers-reduced-motion: reduce) { .ds-etapa, .ds-sidebar { animation: none; } }
"""

# Atalhos ← → sem interferir em sliders e campos de texto.
SCRIPT_TECLADO = """
if (!window.__dsNavegacao) {
  window.__dsNavegacao = true;
  document.addEventListener('keydown', (e) => {
    const t = e.target;
    if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.getAttribute('role') === 'slider')) return;
    if (e.key === 'ArrowRight') document.getElementById('btn-proxima')?.click();
    if (e.key === 'ArrowLeft') document.getElementById('btn-anterior')?.click();
  });
}
"""


# --------------------------------------------------------------------------- #
# Corpo das etapas
# --------------------------------------------------------------------------- #
def duas_colunas(esquerda: list, direita: list) -> rx.Component:
    """Layout padrão: explicação/controles à esquerda (42%), visual à direita (58%).

    Abaixo de 1024px as colunas empilham (explicação primeiro).
    """
    return rx.flex(
        rx.vstack(*esquerda, spacing="4", width=["100%", "100%", "100%", "42%"], flex_shrink="0"),
        rx.vstack(*direita, spacing="4", width=["100%", "100%", "100%", "58%"], min_width="0"),
        direction=rx.breakpoints(initial="column", lg="row"),
        gap="24px",
        width="100%",
        align="start",
    )


def coluna_unica(*filhos) -> rx.Component:
    """Para etapas com um visual largo (ex.: comparação lado a lado, galeria)."""
    return rx.vstack(*filhos, spacing="4", width="100%")


def _cabecalho_etapa(numero: int, total: int, etapa: Etapa) -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.center(
                rx.icon(etapa.icone, size=26, color="white"),
                width="52px", height="52px", border_radius="16px", bg=GRADIENTE_ICONE,
                box_shadow=SOMBRA_DESTAQUE, flex_shrink="0",
            ),
            rx.vstack(
                rx.text(f"ETAPA {numero + 1} DE {total}", size="1", weight="bold", color=PRIMARIA,
                        letter_spacing="0.12em"),
                rx.heading(etapa.titulo, size="8", weight="bold", color=TITULO, line_height="1.1"),
                spacing="1",
            ),
            align="center",
            spacing="4",
        ),
        rx.text(etapa.subtitulo, size="4", color=TEXTO_SECUNDARIO, max_width="900px"),
        spacing="4",
        width="100%",
    )


def _pagina_etapa(numero: int, total: int, etapa: Etapa) -> rx.Component:
    return rx.vstack(
        _cabecalho_etapa(numero, total, etapa),
        etapa.render(),
        spacing="4",
        width="100%",
        class_name="ds-etapa",
    )


# --------------------------------------------------------------------------- #
# Moldura
# --------------------------------------------------------------------------- #
def cabecalho(aula: Aula, S) -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.tooltip(
                rx.icon_button(
                    rx.cond(S.sidebar_aberta, rx.icon("panel-left-close"), rx.icon("history")),
                    on_click=S.alternar_sidebar,
                    variant="soft", color_scheme="gray", size="3", radius="full",
                    style={"background": "rgba(255,255,255,.15)", "color": "white"},
                ),
                content="Mostrar/ocultar a história do algoritmo",
            ),
            rx.vstack(
                rx.text(aula.trilha, size="1", weight="bold", color="#c4b5fd", letter_spacing="0.14em"),
                rx.heading(aula.titulo, size="7", color="white", weight="bold"),
                spacing="0",
            ),
            rx.spacer(),
            rx.vstack(
                rx.text(S.progresso.to_string() + "% concluído", size="2", color="#ddd6fe", weight="medium"),
                rx.progress(value=S.progresso, width="180px", color_scheme="violet", size="2"),
                align="end", spacing="1", display=["none", "none", "flex"],
            ),
            align="center", spacing="4", width="100%",
        ),
        bg=GRADIENTE_CABECALHO,
        padding="18px 28px",
        box_shadow=SOMBRA_CABECALHO,
    )


def trilha(aula: Aula, S) -> rx.Component:
    itens = []
    for i, etapa in enumerate(aula.etapas):
        ativo = S.passo == i
        feito = S.passo > i
        itens.append(
            rx.hstack(
                rx.center(
                    rx.cond(feito, rx.icon("check", size=14), rx.text(str(i + 1), size="1", weight="bold")),
                    width="24px", height="24px", border_radius="50%", flex_shrink="0",
                    bg=rx.cond(ativo, "white", rx.cond(feito, PRIMARIA, BORDA_NEUTRA)),
                    color=rx.cond(ativo, PRIMARIA, rx.cond(feito, "white", TEXTO_SUAVE)),
                ),
                rx.text(etapa.nome, size="2", weight=rx.cond(ativo, "bold", "medium"), white_space="nowrap"),
                on_click=S.ir_para(i),
                cursor="pointer",
                padding="6px 12px 6px 6px",
                border_radius="999px",
                bg=rx.cond(ativo, PRIMARIA, rx.cond(feito, PRIMARIA_CLARA, "white")),
                color=rx.cond(ativo, "white", rx.cond(feito, "#4c1d95", TEXTO_SUAVE)),
                border=rx.cond(ativo, f"1px solid {PRIMARIA}", f"1px solid {BORDA_NEUTRA}"),
                box_shadow=rx.cond(ativo, "0 6px 16px -6px rgba(109,40,217,.7)", "none"),
                transition="all .2s",
                _hover={"transform": "translateY(-1px)", "border_color": PRIMARIA},
                align="center", spacing="2", flex_shrink="0",
            )
        )
    return rx.scroll_area(
        rx.hstack(*itens, spacing="2", padding="12px 28px"),
        type="hover",
        scrollbars="horizontal",
        height="62px",  # obrigatório: sem altura fixa o scroll_area ocupa a tela toda
        flex_shrink="0",
        position="sticky",
        top="0",
        z_index="6",
        bg="rgba(255,255,255,.85)",
        border_bottom=f"1px solid {BORDA}",
        style={"backdrop_filter": "blur(8px)"},
    )


def _tecla(t: str) -> rx.Component:
    return rx.text(t, size="1", weight="bold", padding="0 6px", border="1px solid #cbd5e1",
                   border_bottom_width="3px", border_radius="6px", color=TEXTO_SECUNDARIO, bg="white")


def navegacao(aula: Aula, S) -> rx.Component:
    nomes = [e.nome for e in aula.etapas]
    return rx.hstack(
        rx.button(rx.icon("chevron-left"), "Voltar", id="btn-anterior", on_click=S.anterior,
                  disabled=S.eh_primeiro, variant="soft", size="3", radius="full"),
        rx.spacer(),
        rx.vstack(
            rx.match(S.passo, *[(i, rx.text(n, weight="bold", color=TITULO)) for i, n in enumerate(nomes)],
                     rx.text("")),
            rx.hstack(_tecla("←"), _tecla("→"), rx.text("para navegar", size="1", color=TEXTO_APAGADO),
                      align="center", spacing="1"),
            align="center", spacing="0",
        ),
        rx.spacer(),
        rx.button(rx.cond(S.eh_ultimo, "Fim", "Avançar"), rx.icon("chevron-right"), id="btn-proxima",
                  on_click=S.proxima, disabled=S.eh_ultimo, size="3", radius="full",
                  style={"background": GRADIENTE_BOTAO}),
        position="sticky", bottom="0", width="100%", padding="12px 28px", align="center", z_index="5",
        bg="rgba(255,255,255,.85)", border_top=f"1px solid {BORDA}", style={"backdrop_filter": "blur(10px)"},
    )


def _marco(m: Marco) -> rx.Component:
    return rx.hstack(
        rx.vstack(
            rx.box(width="14px", height="14px", border_radius="50%", bg=SIDEBAR_MARCO,
                   border="3px solid #1e1b4b", box_shadow=f"0 0 0 2px {SIDEBAR_MARCO}", flex_shrink="0"),
            rx.box(width="2px", flex="1", bg=f"linear-gradient({SIDEBAR_MARCO}, #4338ca55)"),
            align="center", spacing="0", align_self="stretch", padding_top="4px",
        ),
        rx.vstack(
            rx.hstack(
                rx.badge(m["ano"], color_scheme="violet", variant="solid", size="2", radius="full"),
                rx.text(m["autor"], size="2", weight="bold", color="#e0e7ff"),
                align="center", spacing="2", wrap="wrap",
            ),
            rx.text(m["titulo"], size="3", weight="bold", color=SIDEBAR_TITULO),
            rx.text(m["texto"], size="2", color=SIDEBAR_TEXTO, line_height="1.55"),
            rx.vstack(
                *[
                    rx.link(
                        rx.hstack(rx.icon("external-link", size=13), rx.text(rotulo, size="1"),
                                  align="center", spacing="1"),
                        href=url, is_external=True, color=SIDEBAR_LINK, _hover={"color": SIDEBAR_LINK_HOVER},
                    )
                    for rotulo, url in m["links"]
                ],
                spacing="1",
            ),
            spacing="2", padding_bottom="22px", width="100%",
        ),
        spacing="3", align="start", width="100%",
    )


def sidebar(aula: Aula, S) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.icon("book-open", color=SIDEBAR_LINK, size=22),
                rx.heading(aula.historia_titulo, size="5", color=SIDEBAR_TITULO),
                rx.spacer(),
                rx.icon_button(rx.icon("x", size=16), on_click=S.alternar_sidebar, variant="ghost",
                               color_scheme="gray", size="1", style={"color": SIDEBAR_TEXTO}),
                align="center", width="100%",
            ),
            *([rx.text(aula.historia_subtitulo, size="2", color=SIDEBAR_SUAVE, font_style="italic")]
              if aula.historia_subtitulo else []),
            rx.divider(color=SIDEBAR_BORDA, margin_y="8px"),
            *[_marco(m) for m in aula.historia],
            spacing="3", padding="22px 20px",
        ),
        width=["100vw", "340px", "380px"],
        min_width=["100vw", "340px", "380px"],
        height="100vh",
        overflow_y="auto",
        bg=SIDEBAR_FUNDO,
        border_right=f"1px solid {SIDEBAR_BORDA}",
        position=["fixed", "sticky"],
        top="0", left="0", z_index="20",
        class_name="ds-sidebar",
    )


# --------------------------------------------------------------------------- #
# Página e app
# --------------------------------------------------------------------------- #
def pagina(aula: Aula, S) -> rx.Component:
    total = len(aula.etapas)
    conteudo = rx.match(
        S.passo,
        *[(i, _pagina_etapa(i, total, e)) for i, e in enumerate(aula.etapas)],
        _pagina_etapa(0, total, aula.etapas[0]),
    )
    return rx.hstack(
        *([rx.cond(S.sidebar_aberta, sidebar(aula, S))] if aula.historia else []),
        rx.flex(
            cabecalho(aula, S),
            trilha(aula, S),
            # flex "1 0 auto": em etapas curtas, empurra a navegação para o rodapé
            rx.box(
                rx.box(conteudo, padding=["16px", "20px 28px 32px"], max_width="1500px", margin_x="auto"),
                flex="1 0 auto",
                width="100%",
            ),
            navegacao(aula, S),
            id="conteudo-aula",
            direction="column",
            flex="1", min_width="0", height="100vh", overflow_y="auto", bg=GRADIENTE_PAGINA,
        ),
        rx.el.style(CSS),
        rx.script(SCRIPT_TECLADO),
        spacing="0", width="100%", align="start",
    )


def criar_app(aula: Aula, estado) -> rx.App:
    """Monta o app Reflex completo a partir da descrição da aula.

    No módulo principal do exemplo:  app = criar_app(AULA, State)
    """
    estado.TOTAL_ETAPAS = len(aula.etapas)
    app = rx.App(stylesheets=[FONTES_URL], style={"font_family": FONTE})
    app.add_page(lambda: pagina(aula, estado), route="/", title=f"{aula.titulo} · Estudo didático")
    return app


def tema() -> rx.Component:
    """Tema Radix do design system. Use no rxconfig.py:

    plugins=[rx.plugins.RadixThemesPlugin(theme=tema())]
    """
    return rx.theme(appearance="light", accent_color="violet", radius="large")


