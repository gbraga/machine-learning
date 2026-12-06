"""Ponto de entrada do app Reflex: monta o layout e registra a página."""

import reflex as rx

from .componentes import SCRIPT_TECLADO, cabecalho, navegacao, sidebar, trilha
from .etapas import TODAS
from .state import State

CSS = """
@keyframes entrar { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: none; } }
@keyframes deslizar { from { opacity: 0; transform: translateX(-24px); } to { opacity: 1; transform: none; } }
.entrada-etapa { animation: entrar .45s cubic-bezier(.2,.8,.2,1); }
.sidebar-entrada { animation: deslizar .35s ease-out; }
.sidebar-entrada::-webkit-scrollbar { width: 8px; }
.sidebar-entrada::-webkit-scrollbar-thumb { background: #4338ca; border-radius: 8px; }
"""


def conteudo() -> rx.Component:
    return rx.match(
        State.passo,
        *[(i, pagina()) for i, pagina in enumerate(TODAS)],
        TODAS[0](),
    )


def index() -> rx.Component:
    return rx.hstack(
        rx.cond(State.sidebar_aberta, sidebar()),
        rx.box(
            cabecalho(),
            trilha(),
            rx.box(conteudo(), padding=["16px", "20px 28px 32px"], max_width="1500px", margin_x="auto"),
            navegacao(),
            flex="1",
            min_width="0",
            height="100vh",
            overflow_y="auto",
            bg="linear-gradient(180deg, #faf5ff 0%, #f8fafc 40%, #ffffff 100%)",
        ),
        rx.el.style(CSS),
        rx.script(SCRIPT_TECLADO),
        spacing="0",
        width="100%",
        align="start",
    )


app = rx.App(
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800"
        "&family=JetBrains+Mono:wght@500;700&display=swap",
    ],
    style={"font_family": "'Inter', system-ui, sans-serif"},
)
app.add_page(index, title="Regressão Linear e Polinomial · Estudo didático")
