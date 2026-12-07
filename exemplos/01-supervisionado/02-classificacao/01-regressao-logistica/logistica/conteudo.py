"""Conteúdo da aula: a lista de etapas e o que cada uma mostra.

Cada função devolve duas_colunas(esquerda=[explicação…], direita=[visual…]).
O cabeçalho de cada etapa (ícone, "ETAPA n DE N", título, subtítulo) vem do objeto Etapa no fim.
"""

from __future__ import annotations

import reflex as rx

from ml_didatico import (
    COR,
    PARAMETROS,
    PRIMARIA,
    QUADRO,
    Aula,
    Etapa,
    aviso,
    banner_cenario,
    card,
    card_grafico,
    cartao_codigo,
    cartao_resumo,
    chip,
    destaque_resultado,
    diagnostico,
    duas_colunas,
    fluxo,
    formula,
    grade,
    grafico,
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
from ml_didatico.formatacao import pct
from ml_didatico.tokens import MONO, RAIO_MEDIO, TEXTO_SUAVE

from .algoritmo import APROVACAO, SPAM
from .graficos import CLASSE
from .historia import LINHA_DO_TEMPO
from .state import FIG_CURVA_PERDA, FIG_TREINO_TESTE, P_EXEMPLO, TAXA_SPAM, State

A, S = APROVACAO, SPAM
n_tr, n_te = len(A.y_tr), len(A.y_te)


# --------------------------------------------------------------------------- #
# Componente local: matriz de confusão (sobe para o DS quando outra aula precisar)
# --------------------------------------------------------------------------- #
def _celula(valor, sigla: str, descricao: str, cor: str) -> rx.Component:
    return rx.vstack(
        rx.text(valor, size="8", weight="bold", color=cor, font_family=MONO, line_height="1"),
        rx.text(sigla, size="2", weight="bold", color=cor),
        rx.text(descricao, size="1", color=TEXTO_SUAVE, text_align="center"),
        align="center",
        spacing="1",
        padding="12px 8px",
        border_radius=RAIO_MEDIO,
        bg=f"{cor}14",
        border=f"2px solid {cor}55",
    )


def _rotulo(texto: str, **props) -> rx.Component:
    return rx.text(texto, size="1", weight="bold", color=TEXTO_SUAVE, text_transform="uppercase",
                   letter_spacing="0.05em", **props)


def matriz_confusao(d, classes: tuple[str, str] = S.classes) -> rx.Component:
    """d: Var dict com vp, fp, fn, vn. Linhas = classe real; colunas = classe prevista."""
    ok, erro = COR["destaque"], COR["erro"]
    return card(
        titulo_secao("Matriz de confusão (teste)", "table"),
        rx.grid(
            rx.box(),
            _rotulo(f"previu {classes[0]}", text_align="center"),
            _rotulo(f"previu {classes[1]}", text_align="center"),
            _rotulo(f"era {classes[0]}", align_self="center"),
            _celula(d["vn"], "VN", "verdadeiro negativo", ok),
            _celula(d["fp"], "FP", f"falso positivo: {classes[0].lower()} marcado como {classes[1].lower()}", erro),
            _rotulo(f"era {classes[1]}", align_self="center"),
            _celula(d["fn"], "FN", f"falso negativo: {classes[1].lower()} que passou", erro),
            _celula(d["vp"], "VP", "verdadeiro positivo", ok),
            columns="auto 1fr 1fr",
            spacing="2",
            width="100%",
            margin_top="10px",
        ),
    )


def _sliders_beta() -> list[rx.Component]:
    return [
        slider_param("β₀", "intercepto: desloca a curva", State.b0, State.b0_txt, State.set_b0,
                     -12, 4, 0.1, indice_cor=0),
        slider_param("β₁", "inclinação: quão abrupta é a subida", State.b1, State.b1_txt, State.set_b1,
                     -1, 3, 0.05, indice_cor=1),
    ]


# --------------------------------------------------------------------------- #
# 1 · O problema
# --------------------------------------------------------------------------- #
def e_problema():
    return duas_colunas(
        esquerda=[
            card(
                md(
                    "Na regressão, o modelo prevê um **número** (preço, consumo). Em **classificação**, "
                    "ele prevê uma **categoria**: spam ou normal, aprovado ou reprovado, doente ou saudável.\n\n"
                    "Apesar do nome, a **regressão logística classifica**. E não responde só “sim” ou "
                    "“não”: responde **a probabilidade** de ser “sim”."
                ),
                rx.hstack(
                    chip("Supervisionado", "amber", "graduation-cap"),
                    chip("Classificação binária", "violet", "split"),
                    chip("Modelo linear", "blue", "trending-up"),
                    wrap="wrap",
                    spacing="2",
                    margin_top="10px",
                ),
            ),
            ponto_chave(md("A saída é uma **probabilidade** entre 0 e 1. A **classe** vem depois, comparando "
                           "essa probabilidade com um **limiar** (normalmente 0,5).")),
            aviso("Por que “regressão”? Por dentro há uma regressão linear (z = β₀ + β₁x₁ + …). "
                  "A função sigmoide, no final, transforma esse número numa probabilidade.",
                  cor="blue", icone="info"),
        ],
        direita=[
            fluxo(
                ("E-mail", "7 palavras suspeitas\n25% maiúsculas", "mail", COR["neutro"]),
                ("Modelo", "z → σ(z)", "brain", COR["modelo"]),
                ("Probabilidade", f"P(spam) =\n{pct(P_EXEMPLO)}", "percent", COR["modelo"]),
                ("Classe", "spam" if P_EXEMPLO >= 0.5 else "normal", "tag", CLASSE[1 if P_EXEMPLO >= 0.5 else 0]),
            ),
            formula(("P(y = 1 | x)", QUADRO["previsao"]), " = σ(", ("β₀", QUADRO["p0"]), " + ",
                    ("β₁", QUADRO["p1"]), ("x₁", QUADRO["entrada"]), " + ", ("β₂", QUADRO["p2"]),
                    ("x₂", QUADRO["entrada"]), ")", tamanho="6",
                    legenda="a probabilidade de ser da classe 1 (spam), dado o que sabemos do e-mail"),
            card(
                titulo_secao("O roteiro desta aula", "map"),
                md(
                    "1. **Uma variável:** horas de estudo → aprovação. A curva, o erro e o treino.\n"
                    "2. **Duas variáveis:** um filtro de spam. Fronteira de decisão, matriz de confusão e limiar.\n"
                    "3. **Quando a fronteira não é reta:** controle de qualidade de peças."
                ),
            ),
        ],
    )


# --------------------------------------------------------------------------- #
# 2 · Dados de entrada
# --------------------------------------------------------------------------- #
def e_dados():
    tab_1d = tabela([("#", "i", None), ("Horas de estudo (x)", "x1", None), ("y (resposta)", "y", COR["destaque"])],
                    State.tabela_dados, altura="330px")
    tab_2d = tabela([("#", "i", None), ("Palavras suspeitas (x₁)", "x1", None), ("Maiúsculas % (x₂)", "x2", None),
                     ("y (resposta)", "y", COR["destaque"])], State.tabela_dados, altura="330px")
    return duas_colunas(
        esquerda=[
            card(seletor([("🎓 Aprovação · 1 variável", "aprovacao"), ("📧 Spam · 2 variáveis", "spam")],
                         State.dados_vis, State.set_dados_vis, rotulo="Conjunto de dados", tamanho="3")),
            rx.cond(State.dados_vis == "aprovacao", tab_1d, tab_2d),
            md("Cada linha é um exemplo **rotulado**: sabemos a resposta certa **y**. "
               "Por convenção, **y = 1** é a classe que queremos detectar (aprovado, spam)."),
        ],
        direita=[
            card_grafico(State.fig_dados, "400px"),
            ponto_chave(md("Repare na **região de mistura**: alunos com 4 a 6 horas aparecem nas duas classes; "
                           "e-mails do meio do gráfico também. Não existe regra perfeita, e por isso o modelo "
                           "responde com **probabilidade**.")),
        ],
    )


# --------------------------------------------------------------------------- #
# 3 · Treino × teste
# --------------------------------------------------------------------------- #
def e_treino_teste():
    return duas_colunas(
        esquerda=[
            card(md(f"Antes de treinar, separamos **{n_te} dos {n_tr + n_te} alunos**. O modelo nunca vê a "
                    "resposta deles. No fim, comparamos o que ele previu com o que aconteceu.\n\n"
                    f"Nos e-mails, a mesma coisa: **{len(S.y_tr)} para treino** e **{len(S.y_te)} para teste**.")),
            grade(
                metrica("Treino", f"{n_tr}", COR["treino"], sufixo="alunos", ajuda="com resposta: o modelo aprende"),
                metrica("Teste", f"{n_te}", COR["teste"], sufixo="alunos", ajuda="resposta escondida até o fim"),
            ),
            ponto_chave(md("Acertar quem você já viu é decorar. **Aprender é acertar quem você não viu.**")),
            aviso("Em classificação, divida mantendo a proporção das classes nos dois lados (amostragem "
                  "estratificada). Senão o teste pode ficar quase só com uma classe.", cor="orange"),
        ],
        direita=[
            card_grafico(FIG_TREINO_TESTE, "380px"),
            aviso("Nesta aula, a cor indica a classe e a forma indica o papel: ● treino, ◇ teste.",
                  cor="blue", icone="palette"),
        ],
    )


# --------------------------------------------------------------------------- #
# 4 · Por que não uma reta?
# --------------------------------------------------------------------------- #
def e_reta():
    return duas_colunas(
        esquerda=[
            card(md("Primeira ideia: usar a **regressão linear** com y = 0 ou 1 e dizer “aprovado” quando "
                    "ŷ ≥ 0,5. Parece funcionar… até chegar um aluno que estudou **24 horas**. Ele é o caso "
                    "**mais óbvio** de todos, mas puxa a reta, o corte anda para a direita e alunos aprovados "
                    "passam a ser classificados como reprovados.")),
            formula(("ŷ", QUADRO["previsao"]), " = ", (State.reta["b0"], QUADRO["p0"]), " + ",
                    (State.reta["b1"], QUADRO["p1"]), " · ", ("x", QUADRO["entrada"]), tamanho="6",
                    legenda="regressão linear (mínimos quadrados) nos rótulos 0 e 1"),
            card(seletor([(f"Só os {n_tr} alunos", "sem"), ("+ aluno que estudou 24 h", "com")],
                         State.extremo, State.set_extremo, rotulo="Dados de treino")),
            grade(
                metrica("Corte (ŷ = 0,5)", State.reta["corte"], COR["modelo"], sufixo="h"),
                metrica("Acertos no treino", State.reta["acertos"], COR["destaque"]),
            ),
            ponto_chave(md("Precisamos de uma curva que **fique entre 0 e 1** e que **sature**: depois de certo "
                           "ponto, mais horas não mudam a resposta, e os casos óbvios param de puxar o modelo."),
                        titulo="A sacada", icone="sparkles"),
        ],
        direita=[
            card_grafico(State.fig_reta, "440px"),
            aviso("A reta também prevê valores abaixo de 0 e acima de 1, que não podem ser probabilidades.",
                  cor="red"),
        ],
    )


# --------------------------------------------------------------------------- #
# 5 · A sigmoide
# --------------------------------------------------------------------------- #
def e_sigmoide():
    return duas_colunas(
        esquerda=[
            formula(("p", QUADRO["previsao"]), " = σ(z) = 1 / (1 + e", ("⁻ᶻ", QUADRO["texto"]), ")", "\n",
                    ("z", QUADRO["texto"]), " = ", (State.b0_txt, QUADRO["p0"]), " ",
                    (State.manual["b1_sinal"], QUADRO["p1"]), " · ", ("x", QUADRO["entrada"]),
                    tamanho="6", legenda="z é a mesma conta da regressão linear; a sigmoide espreme z entre 0 e 1"),
            *_sliders_beta(),
            rx.button(rx.icon("sparkles", size=16), "Revelar o melhor ajuste", on_click=State.revelar_otimo,
                      variant="soft", size="2", width="100%"),
            grade(
                metrica("Corte p = 0,5", State.manual["corte"], COR["modelo"], ajuda="onde z = 0: x = −β₀/β₁"),
                metrica("Acertos no treino", State.manual["acertos"], COR["destaque"]),
            ),
        ],
        direita=[
            card_grafico(State.fig_sigmoide_manual, "400px"),
            ponto_chave(md("z pode ser qualquer número; σ(z) fica **sempre entre 0 e 1**. "
                           "z = 0 → p = 0,5 · z = 2 → 0,88 · z = −2 → 0,12. "
                           "O **corte** (onde a classe muda) fica onde z = 0.")),
            ponto_chave(md("**β₁** controla quão abrupta é a subida; **β₀** desloca a curva para os lados. "
                           "Tente pôr o corte entre 4 e 5 horas sem tocar o botão."),
                        titulo="Experimente", icone="hand"),
        ],
    )


# --------------------------------------------------------------------------- #
# 6 · Medindo o erro
# --------------------------------------------------------------------------- #
def e_erro():
    return duas_colunas(
        esquerda=[
            formula(("J", QUADRO["erro"]), " = −média[ ", ("y", QUADRO["texto"]), "·ln ", ("p", QUADRO["previsao"]),
                    " + (1 − ", ("y", QUADRO["texto"]), ")·ln(1 − ", ("p", QUADRO["previsao"]), ") ]",
                    tamanho="5",
                    legenda="log-loss (entropia cruzada): para cada exemplo só um dos dois termos vale"),
            *_sliders_beta(),
            grade(
                metrica("Log-loss J", State.manual["loss"], COR["erro"], tamanho="6"),
                metrica("Pior aluno", State.manual["pior"], COR["erro"], tamanho="6"),
                metrica("Acertos", State.manual["acertos"], COR["destaque"], tamanho="6"),
                colunas=3,
            ),
            card(
                titulo_secao("Por que não o erro quadrático?", "circle-help"),
                grafico(FIG_CURVA_PERDA, "280px"),
                md("Se a resposta certa é 1 e o modelo diz p = 0,01, o erro quadrático cobra no máximo 1. "
                   "O log-loss cobra **4,6** e cresce sem limite: **errar com confiança sai caro**. "
                   "E, com a sigmoide, o log-loss tem **um único vale** (é convexo), então o gradiente "
                   "descendente sempre acha o fundo."),
            ),
        ],
        direita=[
            card_grafico(State.fig_sigmoide_perda, "330px", titulo="A distância de cada aluno até a curva"),
            card_grafico(State.fig_barras_perda, "250px",
                         titulo="Custo de cada aluno: −ln p se aprovado, −ln(1 − p) se reprovado"),
            ponto_chave(md("Ajuste os β até as barras ficarem baixas **todas ao mesmo tempo**. O mínimo do log-loss "
                           "é o ajuste de **máxima verossimilhança**: os β que tornam os rótulos observados "
                           "mais prováveis.")),
        ],
    )


# --------------------------------------------------------------------------- #
# 7 · Gradiente descendente
# --------------------------------------------------------------------------- #
def e_gradiente():
    return duas_colunas(
        esquerda=[
            formula("β", ("ⱼ", QUADRO["texto"]), " ← βⱼ − ", ("α", QUADRO["soma"]), " · média[ (",
                    ("p", QUADRO["previsao"]), " − ", ("y", QUADRO["texto"]), ") · ", ("xⱼ", QUADRO["entrada"]), " ]",
                    tamanho="5", legenda="o mesmo formato da regressão linear: (previsão − real) × entrada"),
            card(
                seletor([("α = 0,1", "0.1"), ("α = 0,5", "0.5"), ("α = 2", "2")], State.taxa, State.set_taxa,
                        rotulo="Taxa de aprendizado"),
                rx.box(player_iteracoes(State), margin_top="14px"),
            ),
            grade(
                metrica("β₀", State.gd["b0"], PARAMETROS[0]),
                metrica("β₁", State.gd["b1"], PARAMETROS[1]),
                metrica("Log-loss", State.gd["custo"], COR["erro"]),
                metrica("Acertos treino / teste", State.gd["acc_ambos"], COR["destaque"], tamanho="5"),
            ),
            aviso("Não existe fórmula fechada como nos mínimos quadrados: com a sigmoide, a equação "
                  "∂J/∂β = 0 não tem solução “na mão”. Por isso, iteramos.", cor="blue", icone="info"),
            aviso("Antes de treinar, padronizamos x (média 0, desvio 1) para β₀ e β₁ andarem no mesmo ritmo. "
                  "Os valores mostrados já foram convertidos de volta para horas.", cor="amber", icone="scale"),
        ],
        direita=[
            card_grafico(State.fig_gd_curva, "340px"),
            card_grafico(State.fig_gd_custo, "260px"),
            ponto_chave(md("Cada aluno dá um **empurrão** (p − y): aprovados com p baixo puxam a curva para cima; "
                           "reprovados com p alto, para baixo. Quando os empurrões se equilibram, chegamos ao "
                           "mínimo. Compare α = 0,1 (lento) com α = 2 (chega em ~30 passos).")),
        ],
    )


# --------------------------------------------------------------------------- #
# 8 · Lendo os coeficientes
# --------------------------------------------------------------------------- #
def e_coeficientes():
    c = State.chances
    return duas_colunas(
        esquerda=[
            formula("ln(", ("p", QUADRO["previsao"]), " / (1 − ", ("p", QUADRO["previsao"]), ")) = ",
                    (c["b0"], QUADRO["p0"]), " + ", (c["b1"], QUADRO["p1"]), " · ", ("x", QUADRO["entrada"]),
                    tamanho="5", legenda="o log das chances (log-odds ou logit) é uma reta em x"),
            slider_rotulado("Horas de estudo", State.horas, State.set_horas, 0, 9, 0.5, valor_txt=State.horas_txt),
            card(
                rx.vstack(
                    passo_calculo(1, "Log das chances (z)",
                                  texto_colorido("z = ", (c["b0"], PARAMETROS[0]), " + ", (c["b1"], PARAMETROS[1]),
                                                 " × ", (c["h"], COR["treino"]), " = ", (c["z"], COR["modelo"]))),
                    passo_calculo(2, "Chances = eᶻ",
                                  texto_colorido("exp(", (c["z"], COR["modelo"]), ") = ", (c["odds"], COR["modelo"]),
                                                 " para 1 (aprovar ÷ reprovar)")),
                    passo_calculo(3, "Probabilidade = chances / (1 + chances)",
                                  texto_colorido("p = ", (c["p"], COR["modelo"]))),
                    spacing="4",
                ),
            ),
            metrica("Cada hora a mais multiplica as chances por", c["fator"], COR["erro"], sufixo="× (= e^β₁)"),
        ],
        direita=[
            card_grafico(State.fig_logodds, "280px", titulo="No log das chances: uma reta (+1 hora soma β₁)"),
            card_grafico(State.fig_chances_p, "280px", titulo="Na probabilidade: uma curva em S"),
            texto_colorido("De ", (c["h"], COR["destaque"]), " h para ", (c["h1"], COR["erro"]), " h: p vai de ",
                           (c["p"], COR["destaque"]), " para ", (c["p1"], COR["erro"]), " (+", (c["dp"], COR["erro"]),
                           " pontos percentuais)."),
            ponto_chave(md("**β₁ fala de chances, não de probabilidade.** +1 hora sempre multiplica as chances "
                           "pelo mesmo fator, mas o ganho em p depende de onde você está: grande no meio da curva, "
                           "pequeno nas pontas. Mova o slider e compare.")),
        ],
    )


# --------------------------------------------------------------------------- #
# 9 · Duas variáveis
# --------------------------------------------------------------------------- #
def e_duas_variaveis():
    d = State.gd2
    return duas_colunas(
        esquerda=[
            banner_cenario(f"Novo cenário: filtro de spam. {len(S.y_tr)} e-mails de treino, duas variáveis "
                           "por e-mail.", "mail"),
            formula(("z", QUADRO["texto"]), " = ", (d["b0"], QUADRO["p0"]), " + ", (d["b1"], QUADRO["p1"]), "·",
                    ("x₁", QUADRO["entrada"]), " + ", (d["b2"], QUADRO["p2"]), "·", ("x₂", QUADRO["entrada"]),
                    tamanho="5", legenda="x₁ = palavras suspeitas por 100 · x₂ = % de letras maiúsculas"),
            card(player_iteracoes(State)),
            grade(
                metrica("β₀", d["b0"], PARAMETROS[0], tamanho="6"),
                metrica("β₁", d["b1"], PARAMETROS[1], tamanho="6"),
                metrica("β₂", d["b2"], PARAMETROS[2], tamanho="6"),
                colunas=3,
            ),
            grade(
                metrica("Log-loss", d["custo"], COR["erro"], tamanho="6"),
                metrica("Acertos no treino", d["acc"], COR["destaque"], tamanho="6"),
            ),
            card(
                titulo_secao("A fronteira de decisão", "spline"),
                md("p = 0,5 ⇔ z = 0. Isolando x₂:"),
                formula((d["fronteira"], QUADRO["previsao"]), tamanho="4"),
            ),
            ponto_chave(md("A fronteira é uma **reta**: a regressão logística é um **classificador linear**. "
                           "O fundo mostra p: quanto mais forte a cor, maior a certeza do modelo.")),
        ],
        direita=[
            card_grafico(State.fig_mapa_gd, "400px"),
            card_grafico(State.fig_custo_spam, "220px", titulo=f"Log-loss do treino (α = {TAXA_SPAM:g})"),
        ],
    )


# --------------------------------------------------------------------------- #
# 10 · Resultado no teste
# --------------------------------------------------------------------------- #
def e_resultado():
    r = State.resultado
    return duas_colunas(
        esquerda=[
            matriz_confusao(r),
            grade(
                metrica("Acurácia", r["acuracia"], COR["destaque"], ajuda="acertos ÷ total"),
                metrica("Precisão", r["precisao"], COR["modelo"], ajuda="dos marcados como spam, quantos eram"),
                metrica("Recall", r["recall"], COR["modelo"], ajuda="dos spams, quantos pegamos"),
                colunas=3,
            ),
            grade(
                metrica("Log-loss treino", r["loss_tr"], COR["treino"]),
                metrica("Log-loss teste", r["loss_te"], COR["teste"]),
            ),
            diagnostico("Generaliza bem", r["diag"], "grass"),
        ],
        direita=[
            card_grafico(State.fig_mapa_teste, "440px"),
            md("**Falso positivo:** e-mail bom na pasta de spam. **Falso negativo:** spam na caixa de entrada. "
               "Os anéis vermelhos marcam os erros no teste."),
            ponto_chave(md("**Acurácia sozinha engana.** Um filtro que diz “normal” para tudo acerta "
                           f"{pct(1 - S.y_te.mean(), 0)} destes e-mails e não pega spam nenhum. A matriz de "
                           "confusão separa os dois tipos de erro, e eles quase nunca custam o mesmo.")),
        ],
    )


# --------------------------------------------------------------------------- #
# 11 · Escolhendo o limiar
# --------------------------------------------------------------------------- #
def e_limiar():
    c = State.com_limiar
    return duas_colunas(
        esquerda=[
            slider_rotulado("Limiar de decisão", State.limiar, State.set_limiar, 0.05, 0.95, 0.05,
                            valor_txt=State.limiar_txt,
                            extremos=("spam por qualquer suspeita", "spam só com muita certeza")),
            formula(("p", QUADRO["previsao"]), " ≥ ", (State.limiar_txt, QUADRO["soma"]), "  ⇔  ",
                    ("z", QUADRO["texto"]), " ≥ ", (c["z"], QUADRO["soma"]), tamanho="5",
                    legenda="mudar o limiar não retreina nada: só muda onde cortamos"),
            matriz_confusao(c),
            grade(
                metrica("Precisão", c["precisao"], COR["modelo"]),
                metrica("Recall", c["recall"], COR["modelo"]),
                metrica("Acurácia", c["acuracia"], COR["destaque"]),
                colunas=3,
            ),
            diagnostico(c["rotulo"], c["txt"], c["cor"]),
        ],
        direita=[
            card_grafico(State.fig_mapa_limiar, "400px"),
            card_grafico(State.fig_limiar, "260px", titulo="Precisão × recall no teste"),
            ponto_chave(md("A fronteira **desliza em paralelo**. É uma decisão de negócio: no spam, um falso "
                           "positivo (e-mail importante perdido) custa mais, então **suba** o limiar. Num exame de "
                           "triagem, deixar um doente passar custa mais, então **desça**.")),
        ],
    )


# --------------------------------------------------------------------------- #
# 12 · Quando a fronteira não é reta
# --------------------------------------------------------------------------- #
def e_nao_linear():
    q = State.qualidade
    f_lin = formula(("z", QUADRO["texto"]), " = ", ("β₀", QUADRO["p0"]), " + ", ("β₁", QUADRO["p1"]),
                    ("x₁", QUADRO["entrada"]), " + ", ("β₂", QUADRO["p2"]), ("x₂", QUADRO["entrada"]),
                    tamanho="5", legenda="z = 0 é uma reta no plano")
    f_quad = formula(("z", QUADRO["texto"]), " = ", ("β₀", QUADRO["p0"]), " + ", ("β₁", QUADRO["p1"]),
                     ("x₁", QUADRO["entrada"]), " + ", ("β₂", QUADRO["p2"]), ("x₂", QUADRO["entrada"]), "\n + ",
                     ("β₃", QUADRO["p3"]), "(", ("x₁", QUADRO["entrada"]), " − c₁)² + β₄(", ("x₂", QUADRO["entrada"]),
                     " − c₂)²", tamanho="5", legenda="ainda linear nos β, mas z = 0 vira uma elipse no plano")
    return duas_colunas(
        esquerda=[
            banner_cenario("Novo cenário: controle de qualidade. A peça só é aprovada perto do diâmetro "
                           "e do peso ideais.", "factory"),
            card(seletor([("Só x₁ e x₂", "lin"), ("+ distâncias ao centro²", "quad")], State.feats_q,
                         State.set_feats_q, rotulo="Features do modelo")),
            rx.cond(State.feats_q == "quad", f_quad, f_lin),
            grade(
                metrica("Acurácia treino", q["acc_tr"], COR["treino"]),
                metrica("Acurácia teste", q["acc_te"], COR["teste"]),
                metrica("Chutar “reprovada”", q["base"], COR["neutro"], ajuda="no teste"),
                colunas=3,
            ),
            diagnostico(q["rotulo"], q["txt"], q["cor"]),
            ponto_chave(md("A logística é linear **nas features que recebe**. Dê a ela as distâncias ao centro "
                           "ao quadrado e a fronteira se curva. É o mesmo truque das features polinomiais "
                           "da regressão.")),
        ],
        direita=[
            card_grafico(State.fig_qualidade, "460px"),
            aviso("c₁ e c₂ são as médias do treino (≈ 50 mm e 120 g). Mais features trazem mais risco de "
                  "overfitting: avalie sempre no teste.", cor="orange"),
        ],
    )


# --------------------------------------------------------------------------- #
# 13 · Faça uma previsão
# --------------------------------------------------------------------------- #
def e_previsao():
    v = State.previsao
    return duas_colunas(
        esquerda=[
            slider_rotulado("x₁ · palavras suspeitas (por 100)", State.novo_x1, State.set_novo_x1, 0, 12, 0.1,
                            valor_txt=State.novo_x1_txt),
            slider_rotulado("x₂ · letras maiúsculas", State.novo_x2, State.set_novo_x2, 0, 45, 0.5,
                            valor_txt=State.novo_x2_txt),
            card(
                rx.vstack(
                    passo_calculo(1, "Combinação linear",
                                  texto_colorido("z = ", (v["b0"], PARAMETROS[0]), " + ", (v["b1"], PARAMETROS[1]),
                                                 " × ", (v["x1"], COR["treino"]), " + ", (v["b2"], PARAMETROS[2]),
                                                 " × ", (v["x2"], COR["treino"]), " = ", (v["z"], COR["modelo"]))),
                    passo_calculo(2, "Sigmoide",
                                  texto_colorido("p = σ(", (v["z"], COR["modelo"]), ") = ", (v["p"], COR["modelo"]))),
                    passo_calculo(3, "Limiar",
                                  texto_colorido("p ≥ ", (v["limiar"], PRIMARIA), " ?  →  ", (v["classe"], COR["erro"]))),
                    spacing="4",
                ),
            ),
            ponto_chave(md("O limiar é o que você escolheu na etapa **Escolhendo o limiar**. Volte lá, mude e "
                           "veja a mesma probabilidade virar outra decisão."), titulo="Experimente", icone="hand"),
        ],
        direita=[
            card_grafico(State.fig_previsao, "420px"),
            destaque_resultado("Probabilidade de spam", v["p"], None, COR["modelo"]),
            diagnostico(v["classe"], v["txt"], v["cor"]),
        ],
    )


# --------------------------------------------------------------------------- #
# 14 · Resumo
# --------------------------------------------------------------------------- #
CODIGO = """from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.33, stratify=y, random_state=0)

# Atenção: por padrão o sklearn usa regularização L2 (C=1.0); C grande ≈ sem regularização
modelo = make_pipeline(StandardScaler(), LogisticRegression(C=1.0))
modelo.fit(X_tr, y_tr)

p = modelo.predict_proba(X_te)[:, 1]     # probabilidades de y = 1
y_prev = (p >= 0.5).astype(int)          # o limiar é decisão sua
print(confusion_matrix(y_te, y_prev))
print(classification_report(y_te, y_prev))"""


def e_resumo():
    return duas_colunas(
        esquerda=[
            cartao_resumo("sigma", COR["modelo"], "O modelo",
                          "p = σ(β₀ + β₁x₁ + …): uma regressão linear passada pela **sigmoide**. "
                          "A saída é uma **probabilidade**; a classe vem do **limiar**."),
            cartao_resumo("ruler", COR["erro"], "O critério",
                          "**Log-loss** (entropia cruzada): pune muito o erro confiante. "
                          "Minimizá-lo é o mesmo que maximizar a verossimilhança."),
            cartao_resumo("mountain", PARAMETROS[0], "O treino",
                          "Sem fórmula fechada: **gradiente descendente** (ou Newton). O gradiente é a "
                          "média de (p − y)·x. **Padronize** as features."),
            cartao_resumo("check-check", COR["destaque"], "A avaliação",
                          "No **teste**: matriz de confusão, precisão e recall. O **limiar** troca um tipo de "
                          "erro pelo outro. β₁ se lê como **chances** (× e^β₁)."),
        ],
        direita=[
            cartao_resumo("triangle-alert", COR["erro"], "Armadilhas",
                          "- **Classes desbalanceadas:** a acurácia engana; olhe precisão e recall.\n"
                          "- **Fronteira linear:** crie features quando ela não bastar.\n"
                          "- **Classes perfeitamente separáveis:** os β crescem sem parar; use **regularização**.\n"
                          "- **sklearn regulariza por padrão** (C = 1): os β não são os da máxima verossimilhança."),
            cartao_codigo(CODIGO),
            cartao_resumo("compass", PRIMARIA, "Próximos passos",
                          "**Softmax** para mais de duas classes · **Naive Bayes** (a próxima aula) · "
                          "regularização L1/L2 · curva ROC e AUC."),
            ponto_chave(md("A regressão logística é o **neurônio** mais simples: soma ponderada + sigmoide. "
                           "Empilhe vários e você tem uma rede neural."), titulo="A sacada", icone="sparkles"),
        ],
    )


AULA = Aula(
    titulo="Regressão Logística",
    trilha="MACHINE LEARNING · SUPERVISIONADO · CLASSIFICAÇÃO",
    historia=LINHA_DO_TEMPO,
    historia_subtitulo="Da curva de população de Verhulst (1838) ao neurônio das redes neurais.",
    etapas=[
        Etapa("O problema", "rocket", "Prever uma categoria",
              "Classificar é responder “qual classe?”, com uma probabilidade.", e_problema),
        Etapa("Dados de entrada", "database", "Exemplos com a resposta certa",
              "Cada exemplo tem variáveis (x) e um rótulo (y = 0 ou 1).", e_dados),
        Etapa("Treino × teste", "split", "Como saber se o modelo aprendeu?",
              "Guardamos alguns exemplos para a prova final.", e_treino_teste),
        Etapa("Por que não uma reta?", "circle-alert", "Por que não usar a regressão linear?",
              "Um único aluno dedicado mostra o problema.", e_reta),
        Etapa("A sigmoide", "activity", "Uma curva em S para probabilidades",
              "Ajuste β₀ e β₁ à mão e veja a curva se mover.", e_sigmoide),
        Etapa("Medindo o erro", "ruler", "O que é uma probabilidade “boa”?",
              "O log-loss pune quem erra com confiança.", e_erro),
        Etapa("Gradiente descendente", "mountain", "Aprendendo os β passo a passo",
              "Sem fórmula fechada, o modelo desce a montanha do erro.", e_gradiente),
        Etapa("Lendo os coeficientes", "percent", "O que β₁ significa?",
              "Chances, log das chances e o efeito de uma hora a mais.", e_coeficientes),
        Etapa("Duas variáveis", "map", "A fronteira de decisão",
              "Com duas variáveis, a fronteira p = 0,5 é uma reta no plano.", e_duas_variaveis),
        Etapa("Resultado no teste", "trophy", "Funcionou em e-mails novos?",
              "Matriz de confusão, acurácia, precisão e recall.", e_resultado),
        Etapa("Escolhendo o limiar", "sliders-horizontal", "Quando 0,5 não é o melhor corte",
              "Troque um tipo de erro pelo outro.", e_limiar),
        Etapa("Fronteira curva", "shapes", "Quando a fronteira não é reta",
              "Um caso em que o modelo linear falha, e como consertar.", e_nao_linear),
        Etapa("Faça uma previsão", "wand-sparkles", "Classifique um e-mail novo",
              "Mova as variáveis e acompanhe a conta até a decisão.", e_previsao),
        Etapa("Resumo", "graduation-cap", "O que levar desta aula",
              "Modelo, critério, treino, avaliação e armadilhas.", e_resumo),
    ],
)
