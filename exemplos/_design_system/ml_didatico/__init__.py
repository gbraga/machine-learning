"""ml_didatico: design system dos exemplos de Machine Learning.

    from ml_didatico import *          # componentes, layout, tokens, formatação
    from ml_didatico import graficos   # helpers Plotly (pontos, linha, estilizar…)

Documentação: exemplos/_design_system/README.md
"""

from . import graficos, tokens
from .aula import Aula, Etapa, Marco
from .componentes import (
    aviso,
    banner_cenario,
    caixa_fluxo,
    card,
    card_grafico,
    cartao_codigo,
    cartao_resumo,
    chip,
    destaque_resultado,
    diagnostico,
    fluxo,
    formula,
    grade,
    grafico,
    legenda_cor,
    legendas,
    md,
    metrica,
    passo_calculo,
    player_iteracoes,
    ponto_chave,
    seletor,
    slider_param,
    slider_rotulado,
    tabela,
    texto_colorido,
    titulo_secao,
)
from .estado import EstadoAula
from .formatacao import br, pct, sig, sobrescrito, subscrito
from .layout import coluna_unica, criar_app, duas_colunas, tema
from .tokens import CATEGORIAS, COR, MONO, PARAMETROS, PRIMARIA, QUADRO

__version__ = "1.0.0"

__all__ = [
    "Aula", "CATEGORIAS", "COR", "EstadoAula", "Etapa", "MONO", "Marco", "PARAMETROS", "PRIMARIA", "QUADRO",
    "aviso", "banner_cenario", "br", "caixa_fluxo", "card", "card_grafico", "cartao_codigo", "cartao_resumo",
    "chip", "coluna_unica", "criar_app", "destaque_resultado", "diagnostico", "duas_colunas", "fluxo",
    "formula", "grade", "grafico", "graficos", "legenda_cor", "legendas", "md", "metrica", "passo_calculo",
    "pct", "player_iteracoes", "ponto_chave", "seletor", "sig", "slider_param", "slider_rotulado",
    "sobrescrito", "subscrito", "tabela", "tema", "texto_colorido", "titulo_secao", "tokens",
]
