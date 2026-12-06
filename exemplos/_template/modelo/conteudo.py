"""Conteúdo da aula: a lista de etapas e o que cada uma mostra.

TEMPLATE: cada função devolve duas_colunas(esquerda=[explicação…], direita=[visual…]).
O cabeçalho (ícone, "ETAPA n DE N", título, subtítulo) é montado pelo design system
a partir do objeto Etapa no fim deste arquivo.
"""

from __future__ import annotations

from ml_didatico import (
    COR,
    QUADRO,
    Aula,
    Etapa,
    aviso,
    card,
    card_grafico,
    cartao_codigo,
    cartao_resumo,
    chip,
    diagnostico,
    duas_colunas,
    fluxo,
    formula,
    grade,
    legendas,
    md,
    metrica,
    player_iteracoes,
    ponto_chave,
    seletor,
    slider_param,
    tabela,
)

from .historia import LINHA_DO_TEMPO
from .state import TAXA, State


def e_problema():
    return duas_colunas(
        esquerda=[
            card(
                md(
                    "Antes de qualquer modelo sofisticado, existe o mais simples de todos: "
                    "**prever sempre o mesmo número**. Ele não usa entrada nenhuma, mas serve de "
                    "**régua**: todo modelo de verdade precisa ser melhor que ele."
                ),
                chip("Baseline", "violet", "ruler"),
            ),
            ponto_chave(md("Se o seu modelo não vence o **modelo da média**, ele não aprendeu nada útil.")),
        ],
        direita=[
            fluxo(
                ("Entrada", "nenhuma", "circle-off", COR["neutro"]),
                ("Modelo", "ŷ = c", "brain", COR["modelo"]),
                ("Saída", "sempre c", "target", COR["erro"]),
            ),
            formula(("ŷ", QUADRO["previsao"]), " = ", ("c", QUADRO["p0"]),
                    legenda="a previsão é uma constante, igual para todo exemplo"),
        ],
    )


def e_dados():
    return duas_colunas(
        esquerda=[
            card(
                seletor([("🛵 Entregas", "entregas"), ("📝 Notas", "notas")], State.conjunto,
                         State.set_conjunto, rotulo="Escolha o conjunto de dados", tamanho="3"),
            ),
            tabela([("#", "i", None), ("y", "y", COR["destaque"])], State.tabela_dados, altura="320px"),
        ],
        direita=[
            card_grafico(State.fig_dados),
            ponto_chave(md("**Cada linha da tabela é um ponto do gráfico.** Olhe os dados antes de modelar.")),
        ],
    )


def e_modelo():
    return duas_colunas(
        esquerda=[
            formula(("MSE", QUADRO["soma"]), " = média de (", ("y", QUADRO["texto"]), " − ",
                    ("c", QUADRO["p0"]), ")²", tamanho="6"),
            slider_param("c", "constante", State.c, State.c_txt, State.set_c,
                         State.faixa_c[0], State.faixa_c[1], 0.1, indice_cor=0),
            grade(metrica("MSE do seu chute", State.mse_txt, COR["erro"]), colunas=1),
            ponto_chave(md("Mova o slider: o erro é menor quando a linha passa **no meio** dos pontos."),
                        titulo="Experimente", icone="hand"),
        ],
        direita=[
            card_grafico(State.fig_modelo),
            legendas((COR["treino"], "dados"), (COR["modelo"], "modelo"), (COR["erro"], "erro")),
        ],
    )


def e_treino():
    return duas_colunas(
        esquerda=[
            formula(("c", QUADRO["p0"]), " ← ", ("c", QUADRO["p0"]), " − ", ("α", QUADRO["soma"]), " · ",
                    ("∂J/∂c", QUADRO["erro"]), tamanho="6", legenda=f"gradiente descendente com α = {TAXA}"),
            card(player_iteracoes(State)),
            grade(
                metrica("c", State.gd["c"], COR["modelo"]),
                metrica("Custo", State.gd["custo"], COR["erro"]),
                colunas=2,
            ),
            aviso("O gradiente vai a zero quando c chega à média: é ali que o custo é mínimo.", cor="blue",
                  icone="info"),
        ],
        direita=[card_grafico(State.fig_gd, "360px"), card_grafico(State.fig_custo, "300px")],
    )


def e_resultado():
    return duas_colunas(
        esquerda=[
            grade(
                metrica("Melhor c (= média)", State.resultado["media"], COR["destaque"]),
                metrica("Erro típico (RMSE)", State.resultado["rmse"], COR["erro"], sufixo=State.unidade),
                colunas=2,
            ),
            diagnostico(State.resultado["rotulo"], State.resultado["txt"], State.resultado["cor"]),
        ],
        direita=[
            ponto_chave(md("O valor que minimiza o erro quadrático é a **média**. Guarde esse número: "
                           "é a nota mínima que qualquer modelo seu precisa superar.")),
        ],
    )


CODIGO = """from sklearn.dummy import DummyRegressor

baseline = DummyRegressor(strategy="mean").fit(X_tr, y_tr)
print(baseline.score(X_te, y_te))  # R² = 0 por definição"""


def e_resumo():
    return duas_colunas(
        esquerda=[
            cartao_resumo("target", COR["modelo"], "O modelo", "ŷ = c, uma constante."),
            cartao_resumo("ruler", COR["erro"], "O critério", "Minimizar o **MSE**; a solução é a **média**."),
            cartao_resumo("compass", COR["destaque"], "Próximos passos", "Use como **baseline** de toda regressão."),
        ],
        direita=[cartao_codigo(CODIGO)],
    )


AULA = Aula(
    titulo="Template · Modelo da Média",
    trilha="MACHINE LEARNING · TEMPLATE DO DESIGN SYSTEM",
    historia=LINHA_DO_TEMPO,
    historia_subtitulo="Substitua pela história real do algoritmo.",
    etapas=[
        Etapa("O problema", "rocket", "O modelo mais simples possível",
              "Prever sempre o mesmo número. Parece bobo, mas é a régua de todos os outros.", e_problema),
        Etapa("Dados de entrada", "database", "Os dados",
              "Uma lista de observações. Escolha o cenário.", e_dados),
        Etapa("O modelo", "trending-up", "Ajustando à mão",
              "Escolha um valor de c e veja o erro mudar.", e_modelo),
        Etapa("Treinando", "mountain", "Aprendendo passo a passo",
              "O gradiente descendente encontra o melhor c sozinho.", e_treino),
        Etapa("Resultado", "trophy", "Resultado", "O melhor c e o erro que sobra.", e_resultado),
        Etapa("Resumo", "graduation-cap", "Resumo", "O que levar desta aula.", e_resumo),
    ],
)
