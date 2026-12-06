"""O conteúdo das 13 etapas e a descrição da aula (AULA), sobre o design system ml_didatico."""

from __future__ import annotations

import reflex as rx

from ml_didatico import (
    MONO,
    PRIMARIA,
    QUADRO,
    Aula,
    Etapa,
    card,
    chip,
    duas_colunas,
    formula,
    grafico,
    legenda_cor,
    md,
    metrica,
    passo_calculo,
    ponto_chave,
    slider_param,
    tabela,
)

from . import graficos as g
from .historia import LINHA_DO_TEMPO
from .state import GRAU_MAX, MELHOR_GRAU, N_ITER, State


VIOLETA = PRIMARIA
# Atalhos para as cores do quadro-negro (tokens.QUADRO) com os nomes deste exemplo
Q = {
    "y": QUADRO["texto"], "yhat": QUADRO["previsao"], "x": QUADRO["entrada"], "err": QUADRO["erro"],
    "sum": QUADRO["soma"], "med": QUADRO["destaque"], "op": QUADRO["operador"],
    "b0": QUADRO["p0"], "b1": QUADRO["p1"], "b2": QUADRO["p2"], "b3": QUADRO["p3"],
}


# --------------------------------------------------------------------------- #
# Parte 1 — Regressão linear
# --------------------------------------------------------------------------- #
def _caixa_fluxo(titulo: str, valor: str, icone: str, cor: str) -> rx.Component:
    return rx.vstack(
        rx.center(rx.icon(icone, size=30, color="white"), width="64px", height="64px",
                  border_radius="20px", bg=cor, box_shadow=f"0 12px 24px -10px {cor}"),
        rx.text(titulo, size="2", weight="bold", color="#64748b", text_transform="uppercase"),
        rx.text(valor, size="4", weight="bold", color="#0f172a", font_family=MONO, text_align="center"),
        align="center",
        spacing="2",
        flex="1",
    )


def _seta() -> rx.Component:
    return rx.icon("arrow-right", size=30, color="#c4b5fd", flex_shrink="0")


def e0_problema() -> rx.Component:
    return duas_colunas(
        esquerda=[
            card(
                md(
                    "**Regressão** é a tarefa de prever um **valor numérico contínuo**: um preço, "
                    "uma temperatura, um consumo, uma quantidade de vendas.\n\n"
                    "Ela faz parte do **aprendizado supervisionado**: o algoritmo recebe exemplos "
                    "*(entrada → resposta correta)* e descobre a regra que liga uma coisa à outra."
                ),
                rx.hstack(
                    chip("Preço de imóvel", "violet", "house"),
                    chip("Consumo de combustível", "amber", "fuel"),
                    chip("Demanda de vendas", "blue", "shopping-cart"),
                    chip("Temperatura", "red", "thermometer"),
                    wrap="wrap",
                    spacing="2",
                    margin_top="8px",
                ),
            ),
            ponto_chave(
                md(
                    "Regressão prevê **quanto** (um número). Classificação prevê **qual** "
                    "(uma categoria). Os dois são aprendizado supervisionado."
                )
            ),
            card(
                rx.text("O que você vai ver", weight="bold", size="4", color="#1e1b4b"),
                md(
                    "1. **Etapas 2–8 · Regressão linear**: os dados, a reta, o erro e duas formas "
                    "de encontrar a melhor reta (fórmula exata e gradiente descendente).\n"
                    "2. **Etapas 9–12 · Regressão polinomial**: quando a reta não basta, como "
                    "escolher o grau certo e o perigo do *overfitting*.\n"
                    "3. **Etapa 13 · Resumo** e o código equivalente em scikit-learn."
                ),
            ),
        ],
        direita=[
            card(
                rx.text("A ideia em uma imagem", weight="bold", size="4", color="#1e1b4b", margin_bottom="16px"),
                rx.hstack(
                    _caixa_fluxo("Entrada x", "85 m²", "ruler", g.TREINO),
                    _seta(),
                    _caixa_fluxo("Modelo f", "aprende com\nexemplos", "brain", g.MODELO),
                    _seta(),
                    _caixa_fluxo("Saída ŷ", "R$ 390 mil", "badge-dollar-sign", g.RESIDUO),
                    align="center",
                    width="100%",
                    spacing="2",
                ),
            ),
            formula(
                ("y", Q["y"]), " = ", ("f(x)", Q["yhat"]), " + ", ("ε", Q["err"]),
                legenda="valor real = padrão que o modelo aprende + ruído que nenhum modelo prevê",
            ),
            rx.grid(
                metrica("y", "valor real", g.TREINO, "a resposta correta"),
                metrica("ŷ (y-chapéu)", "previsão", g.MODELO, "o que o modelo calcula"),
                metrica("ε (épsilon)", "ruído", g.RESIDUO, "o que sobra, aleatório"),
                columns="3",
                spacing="3",
                width="100%",
            ),
        ],
    )


def e1_dados() -> rx.Component:
    return duas_colunas(
        esquerda=[
            card(
                rx.text("Escolha o conjunto de dados", weight="bold", size="3", margin_bottom="8px"),
                rx.segmented_control.root(
                    rx.segmented_control.item("🏠 Imóveis", value="imoveis"),
                    rx.segmented_control.item("⛽ Combustível", value="combustivel"),
                    value=State.dataset,
                    on_change=State.set_dataset,
                    size="3",
                    width="100%",
                ),
                rx.text(State.ds_descricao, size="3", color="#475569", margin_top="12px"),
            ),
            card(
                rx.hstack(
                    rx.vstack(
                        rx.text("FEATURE (x)", size="1", weight="bold", color=g.TREINO),
                        rx.text(State.ds_x, size="4", weight="bold"),
                        rx.text("o que sabemos", size="1", color="#64748b"),
                        spacing="0",
                        flex="1",
                    ),
                    rx.icon("arrow-right", color="#c4b5fd"),
                    rx.vstack(
                        rx.text("ALVO (y)", size="1", weight="bold", color=g.MEDIA),
                        rx.text(State.ds_y, size="4", weight="bold"),
                        rx.text("o que queremos prever", size="1", color="#64748b"),
                        spacing="0",
                        flex="1",
                    ),
                    align="center",
                    width="100%",
                ),
            ),
            tabela(
                [("#", "i", None), ("x", "x", g.TREINO), ("y", "y", g.MEDIA)],
                State.tabela_dados,
                altura="300px",
            ),
        ],
        direita=[
            card(grafico(State.fig_dados), padding="10px"),
            ponto_chave(
                md(
                    "**Cada linha da tabela é um ponto no gráfico.** Antes de qualquer modelo, "
                    "olhe os dados: a nuvem parece uma **reta** ou uma **curva**? Essa primeira "
                    "olhada já sugere qual modelo usar."
                )
            ),
        ],
    )


def e2_split() -> rx.Component:
    return duas_colunas(
        esquerda=[
            card(
                md(
                    "Os dados são embaralhados e divididos em dois grupos:\n\n"
                    "- **Treino (75%)**: o modelo vê o **x e a resposta correta y**. É daqui que ele aprende.\n"
                    "- **Teste (25%)**: o modelo vê **só o x**. O y fica trancado e só é usado no "
                    "final, para conferir as previsões."
                ),
                rx.grid(
                    metrica("Total", State.ds_contagem["total"], "#334155"),
                    metrica("Treino", State.ds_contagem["treino"], g.TREINO),
                    metrica("Teste", State.ds_contagem["teste"], g.TESTE),
                    columns="3",
                    spacing="3",
                    margin_top="12px",
                ),
            ),
            ponto_chave(
                md(
                    "É como estudar por uma **lista de exercícios resolvidos** (treino) e fazer "
                    "uma **prova com questões novas** (teste). Avaliar o modelo nos dados de treino "
                    "seria deixar o aluno corrigir a própria lista."
                ),
                titulo="Analogia",
                icone="graduation-cap",
            ),
            rx.grid(
                rx.vstack(
                    rx.hstack(rx.icon("circle-check", color=g.TREINO, size=16),
                              rx.text("Treino: com resposta", weight="bold", size="2", color=g.TREINO), spacing="1"),
                    tabela([("x", "x", None), ("y ✓ resposta correta", "y", g.MEDIA)], State.tabela_treino, "260px"),
                    width="100%",
                ),
                rx.vstack(
                    rx.hstack(rx.icon("lock", color=g.TESTE, size=16),
                              rx.text("Teste: resposta escondida", weight="bold", size="2", color=g.TESTE), spacing="1"),
                    tabela([("x", "x", None)], State.tabela_teste, "260px"),
                    rx.text("y = 🔒 ? (revelado na etapa 8)", size="2", color=g.TESTE, weight="bold"),
                    width="100%",
                ),
                columns="2",
                spacing="3",
                width="100%",
            ),
        ],
        direita=[
            card(grafico(State.fig_split), padding="10px"),
            rx.hstack(
                legenda_cor(g.TREINO, "treino: o modelo aprende com estes"),
                legenda_cor(g.TESTE, "teste: só para conferir no fim", "2px"),
                spacing="5",
                wrap="wrap",
            ),
        ],
    )


def _sliders_manuais() -> rx.Component:
    return rx.vstack(
        slider_param("β₀", "intercepto", State.b0, State.b0_txt, State.set_b0,
                     State.faixa_b0[0], State.faixa_b0[1], State.faixa_b0[2], indice_cor=0),
        slider_param("β₁", "inclinação", State.b1, State.b1_txt, State.set_b1,
                     State.faixa_b1[0], State.faixa_b1[1], State.faixa_b1[2], indice_cor=1),
        spacing="3",
        width="100%",
    )


def e3_modelo() -> rx.Component:
    return duas_colunas(
        esquerda=[
            formula(
                ("ŷ", Q["yhat"]), " = ", ("β₀", Q["b0"]), " + ", ("β₁", Q["b1"]), " · ", ("x", Q["x"]),
                legenda="previsão = intercepto + inclinação × entrada",
            ),
            card(
                rx.vstack(
                    rx.text(
                        rx.text("β₀ (intercepto): ", as_="span", color=g.B0, weight="bold"),
                        "onde a reta corta o eixo vertical, ou seja, a previsão quando x = 0.",
                        size="3",
                    ),
                    rx.text(
                        rx.text("β₁ (inclinação): ", as_="span", color=g.B1, weight="bold"),
                        "quanto ŷ muda quando x aumenta 1 unidade. Positivo, a reta sobe; negativo, desce.",
                        size="3",
                    ),
                    spacing="3",
                ),
            ),
            _sliders_manuais(),
            ponto_chave(
                md(
                    "**Mexa nos controles e tente passar a reta pelo meio dos pontos.** "
                    "\"Treinar\" o modelo é exatamente isso: achar os valores de β₀ e β₁. "
                    "A pergunta é: *como saber qual reta é a melhor?*"
                ),
                titulo="Experimente",
                icone="hand",
            ),
        ],
        direita=[card(grafico(State.fig_manual, "460px"), padding="10px")],
    )


def e4_erro() -> rx.Component:
    return duas_colunas(
        esquerda=[
            formula(
                ("resíduo", Q["err"]), " = ", ("y", Q["y"]), " − ", ("ŷ", Q["yhat"]), "\n",
                ("MSE", Q["sum"]), " = ", ("(1/n) · Σ (y − ŷ)²", Q["err"]),
                tamanho="6",
                legenda="Erro Quadrático Médio: a média dos erros ao quadrado",
            ),
            card(
                rx.text("Por que elevar ao quadrado?", weight="bold", size="3"),
                md(
                    "1. **Sinal**: erros para cima (+) e para baixo (−) não se cancelam.\n"
                    "2. **Erros grandes pesam muito mais**: errar por 10 custa 100; errar por 1 custa 1.\n"
                    "3. **A função fica lisa**, sem bicos, e o cálculo diferencial consegue achar o "
                    "mínimo exato (próxima etapa)."
                ),
            ),
            _sliders_manuais(),
            card(
                rx.grid(
                    metrica("MSE do seu chute", State.mse_manual_txt, g.RESIDUO),
                    metrica("Melhor possível", State.mse_otimo_txt, g.MEDIA),
                    columns="2",
                    spacing="3",
                ),
                rx.text("Qualidade do seu chute: " + State.qualidade_chute.to_string() + "%",
                        size="2", weight="bold", margin_top="12px"),
                rx.progress(value=State.qualidade_chute, color_scheme=State.cor_chute, size="3"),
                rx.button(rx.icon("sparkles"), "Revelar a melhor reta", on_click=State.revelar_otimo,
                          variant="soft", margin_top="12px", width="100%"),
            ),
        ],
        direita=[
            card(grafico(State.fig_residuos), padding="10px"),
            ponto_chave(
                md(
                    "Cada **linha vermelha** é o erro de um ponto. O objetivo do treino é encontrar "
                    "a reta que deixa a **soma dos quadrados** dessas linhas a menor possível. "
                    "Daí o nome do método: **mínimos quadrados**."
                )
            ),
            tabela(
                [("x", "x", None), ("y real", "y", g.TREINO), ("ŷ previsto", "yh", g.MODELO),
                 ("erro y − ŷ", "e", g.RESIDUO), ("erro²", "e2", g.RESIDUO)],
                State.tabela_residuos,
                "240px",
            ),
        ],
    )


def e5_minimos_quadrados() -> rx.Component:
    return duas_colunas(
        esquerda=[
            card(
                rx.vstack(
                    passo_calculo(
                        "1", "Calcule as médias",
                        formula(("x̄", Q["med"]), " = ", State.mq["x_med"], "    ",
                                ("ȳ", Q["med"]), " = ", State.mq["y_med"], tamanho="4"),
                    ),
                    passo_calculo(
                        "2", "Some os produtos dos desvios (covariação)",
                        formula(("Sxy", Q["sum"]), " = Σ(x−x̄)(y−ȳ) = ", State.mq["sxy"], tamanho="3"),
                    ),
                    passo_calculo(
                        "3", "Some os desvios de x ao quadrado (variação)",
                        formula(("Sxx", Q["sum"]), " = Σ(x−x̄)² = ", State.mq["sxx"], tamanho="3"),
                    ),
                    passo_calculo(
                        "4", "Inclinação",
                        formula(("β₁", Q["b1"]), " = Sxy / Sxx = ", (State.mq["b1"], Q["b1"]), tamanho="4"),
                    ),
                    passo_calculo(
                        "5", "Intercepto",
                        formula(("β₀", Q["b0"]), " = ȳ − β₁·x̄ = ", (State.mq["b0"], Q["b0"]), tamanho="4"),
                    ),
                    spacing="4",
                    width="100%",
                ),
            ),
            ponto_chave(
                md(
                    "**β₁ = Sxy / Sxx** quer dizer \"quanto x e y variam juntos, dividido por quanto x "
                    "varia sozinho\". E como β₀ = ȳ − β₁·x̄, **a reta sempre passa pelo ponto "
                    "médio (x̄, ȳ)**, o X verde no gráfico."
                )
            ),
            card(
                rx.text("Forma matricial (vale para qualquer número de variáveis)", weight="bold", size="2"),
                formula(("β", Q["b1"]), " = (XᵀX)⁻¹ Xᵀ ", ("y", Q["y"]), tamanho="5"),
                rx.text("É a mesma conta, escrita para muitas colunas. Vamos reutilizá-la na regressão polinomial.",
                        size="2", color="#64748b"),
                padding="14px",
            ),
        ],
        direita=[
            card(grafico(State.fig_mq), padding="10px"),
            rx.text("Os cálculos ponto a ponto (dados de treino)", weight="bold", size="3", color="#1e1b4b"),
            tabela(
                [("x", "x", None), ("y", "y", None), ("x − x̄", "dx", g.TREINO), ("y − ȳ", "dy", g.MEDIA),
                 ("(x−x̄)(y−ȳ)", "p", g.B1), ("(x−x̄)²", "dx2", g.B0)],
                State.tabela_mq,
                "260px",
            ),
        ],
    )


def e6_gradiente() -> rx.Component:
    return duas_colunas(
        esquerda=[
            formula(
                ("β", Q["b1"]), " ← ", ("β", Q["b1"]), " − ", ("α", Q["sum"]), " · ", ("∂J/∂β", Q["err"]),
                tamanho="6",
                legenda="novo parâmetro = parâmetro atual − taxa de aprendizado × gradiente do erro",
            ),
            card(
                md(
                    "**Analogia:** você está numa montanha, no meio do nevoeiro, e quer chegar ao vale. "
                    "Sente com os pés para onde o chão desce (o **gradiente**) e dá um passo "
                    "naquela direção. O tamanho do passo é a **taxa de aprendizado α**."
                ),
            ),
            card(
                rx.text("Taxa de aprendizado α", weight="bold", size="2", margin_bottom="6px"),
                rx.segmented_control.root(
                    rx.segmented_control.item("0,01", value="0.01"),
                    rx.segmented_control.item("0,1", value="0.1"),
                    rx.segmented_control.item("0,95", value="0.95"),
                    rx.segmented_control.item("1,05", value="1.05"),
                    value=State.taxa,
                    on_change=State.set_taxa,
                    width="100%",
                ),
                rx.hstack(
                    rx.text("Iteração", weight="bold", size="2"),
                    rx.spacer(),
                    rx.text(State.gd["iter"] + f" / {N_ITER}", weight="bold", font_family=MONO, color=VIOLETA),
                    margin_top="14px",
                    width="100%",
                ),
                rx.slider(value=[State.iteracao], min=0, max=N_ITER, step=1, on_change=State.set_iteracao,
                          size="3", margin_top="6px"),
                rx.hstack(
                    rx.button(rx.icon("skip-back", size=16), on_click=State.ir_iter_zero, variant="soft", size="2"),
                    rx.button("+1", on_click=State.avancar_iter(1), variant="soft", size="2"),
                    rx.button("+10", on_click=State.avancar_iter(10), variant="soft", size="2"),
                    rx.button(
                        rx.cond(State.animando, rx.icon("pause", size=16), rx.icon("play", size=16)),
                        rx.cond(State.animando, "Pausar", "Animar"),
                        on_click=State.animar,
                        size="2",
                        flex="1",
                    ),
                    spacing="2",
                    margin_top="12px",
                    width="100%",
                ),
            ),
            rx.grid(
                metrica("β₀", State.gd["b0"], g.B0),
                metrica("β₁", State.gd["b1"], g.B1),
                metrica("Custo J (MSE)", State.gd["custo"], g.RESIDUO),
                metrica("Gradiente ∂J/∂β₁", State.gd["g1"], "#334155", "≈ 0 quando chega ao vale"),
                columns="2",
                spacing="3",
                width="100%",
            ),
            rx.callout(State.gd_status["txt"], icon="info", color_scheme=State.gd_status["cor"], size="2", width="100%"),
        ],
        direita=[
            card(grafico(State.fig_gd_ajuste, "360px"), padding="10px"),
            card(grafico(State.fig_gd_custo, "300px"), padding="10px"),
            ponto_chave(
                md(
                    "Se já existe fórmula exata, **por que aprender assim?** Porque com milhões de "
                    "exemplos e milhares de variáveis inverter (XᵀX) fica caro demais. O gradiente "
                    "descendente escala, e é **o mesmo método que treina redes neurais**. "
                    "Teste α = 1,05 para ver o que acontece quando o passo é grande demais."
                ),
                titulo="Por que isso importa",
                icone="zap",
            ),
        ],
    )


def e7_resultado() -> rx.Component:
    return duas_colunas(
        esquerda=[
            formula((State.resultado["eq"], Q["yhat"]), tamanho="6", legenda="o modelo treinado"),
            card(
                rx.hstack(rx.icon("message-square-quote", color=VIOLETA), rx.text("Interpretação", weight="bold"),
                          spacing="2"),
                rx.text(State.resultado["interp"], size="4", margin_top="6px"),
            ),
            rx.grid(
                metrica("R² no treino", State.resultado["r2_tr"], g.TREINO, "1 = perfeito · 0 = chutar a média"),
                metrica("R² no teste", State.resultado["r2_te"], g.TESTE, "o que realmente importa"),
                metrica("RMSE no teste", State.resultado["rmse_te"], g.RESIDUO, "erro típico",
                        sufixo=State.resultado["unid_y"]),
                metrica("MAE no teste", State.resultado["mae_te"], g.RESIDUO, "erro absoluto médio",
                        sufixo=State.resultado["unid_y"]),
                columns="2",
                spacing="3",
                width="100%",
            ),
            rx.cond(
                State.resultado["bom"] == "sim",
                ponto_chave(
                    md(
                        "**R²** é a fração da variação de y que o modelo explica. Um R² de teste perto "
                        "do de treino mostra que o modelo **generalizou**: acerta dados que nunca viu."
                    )
                ),
                rx.callout(
                    "O R² de teste ficou baixo (pode até ser negativo, pior que chutar a média). "
                    "A reta não serve para estes dados, e a etapa seguinte mostra por quê.",
                    icon="triangle-alert",
                    color_scheme="red",
                    size="2",
                ),
            ),
        ],
        direita=[
            card(grafico(State.fig_resultado, "460px"), padding="10px"),
            rx.hstack(
                legenda_cor(g.TESTE, "teste: agora com a resposta revelada", "2px"),
                legenda_cor(g.RESIDUO, "erro da previsão em cada ponto de teste"),
                spacing="5",
                wrap="wrap",
            ),
        ],
    )


# --------------------------------------------------------------------------- #
# Parte 2 — Regressão polinomial
# --------------------------------------------------------------------------- #
def _banner_cenario() -> rx.Component:
    return rx.callout(
        "Novo cenário: consumo de combustível (L/100 km) × velocidade (km/h). "
        "O carro gasta mais devagar demais e rápido demais.",
        icon="fuel",
        color_scheme="amber",
        size="2",
        width="100%",
    )


def e8_reta_nao_basta() -> rx.Component:
    return duas_colunas(
        esquerda=[
            _banner_cenario(),
            card(
                md(
                    "O consumo é alto em velocidades **baixas** (marchas curtas) e **altas** "
                    "(resistência do ar), e mínimo no meio. A relação tem formato de **U**.\n\n"
                    "A melhor reta possível, calculada por mínimos quadrados, fica quase "
                    "**horizontal**: ela não tem como dobrar."
                ),
            ),
            metrica("R² da melhor reta (treino)", State.r2_reta_na_curva, g.RESIDUO, "quase zero: explica quase nada"),
            ponto_chave(
                md(
                    "**Diagnóstico pelos resíduos:** num bom modelo, os resíduos parecem ruído "
                    "aleatório em volta do zero. Aqui eles formam um **U**: sobrou um padrão que "
                    "o modelo não capturou. É o sinal de **underfitting** (modelo simples demais)."
                ),
                titulo="Como perceber",
                icone="search",
            ),
        ],
        direita=[
            card(grafico(State.fig_reta_na_curva, "380px"), padding="10px"),
            card(
                rx.text("Gráfico de resíduos (y − ŷ) × x", weight="bold", size="2", color=g.RESIDUO),
                grafico(State.fig_residuos_padrao, "280px"),
                padding="10px",
            ),
        ],
    )


def e9_features() -> rx.Component:
    return duas_colunas(
        esquerda=[
            _banner_cenario(),
            formula(
                ("ŷ", Q["yhat"]), " = ", ("β₀", Q["b0"]), " + ", ("β₁", Q["b1"]), "·", ("x", Q["x"]),
                " + ", ("β₂", Q["b2"]), "·", ("x²", Q["x"]),
                rx.cond(State.grau_feat == "3", " + ", ""),
                (rx.cond(State.grau_feat == "3", "β₃", ""), Q["b3"]),
                rx.cond(State.grau_feat == "3", "·", ""),
                (rx.cond(State.grau_feat == "3", "x³", ""), Q["x"]),
                tamanho="6",
            ),
            card(
                rx.text("Grau do polinômio", weight="bold", size="2", margin_bottom="6px"),
                rx.segmented_control.root(
                    rx.segmented_control.item("Grau 2 (parábola)", value="2"),
                    rx.segmented_control.item("Grau 3", value="3"),
                    value=State.grau_feat,
                    on_change=State.set_grau_feat,
                    width="100%",
                ),
                rx.text("Modelo ajustado:", size="2", weight="bold", margin_top="12px"),
                rx.text(State.feat_eq["eq"], font_family=MONO, size="2", color=VIOLETA, weight="bold"),
                rx.text("R² (treino): " + State.feat_eq["r2"], size="2", margin_top="4px"),
            ),
            ponto_chave(
                md(
                    "**Continua sendo regressão *linear*!** O modelo é linear **nos coeficientes β**, "
                    "não em x. Para o algoritmo, x² é só mais uma coluna. Por isso a solução é "
                    "a mesma da etapa 6: **β = (XᵀX)⁻¹ Xᵀ y**."
                ),
                titulo="A sacada",
            ),
            rx.callout(
                "Atenção à escala: x vai até ~146, mas x³ passa de 3 milhões. Colunas de tamanhos tão "
                "diferentes atrapalham as contas; na prática, padronize x antes (este app faz isso).",
                icon="triangle-alert",
                color_scheme="orange",
                size="1",
            ),
        ],
        direita=[
            card(grafico(State.fig_feat, "400px"), padding="10px"),
            rx.text("A matriz de features que o modelo enxerga", weight="bold", size="3", color="#1e1b4b"),
            rx.cond(
                State.grau_feat == "3",
                tabela([("x", "x", g.TREINO), ("x²", "x2", "#d97706"), ("x³", "x3", "#16a34a"), ("y", "y", g.MEDIA)],
                       State.tabela_features, "230px"),
                tabela([("x", "x", g.TREINO), ("x²", "x2", "#d97706"), ("y", "y", g.MEDIA)],
                       State.tabela_features, "230px"),
            ),
        ],
    )


def e10_grau() -> rx.Component:
    return duas_colunas(
        esquerda=[
            card(
                rx.hstack(
                    rx.text("Grau do polinômio", weight="bold", size="3"),
                    rx.spacer(),
                    rx.text(State.grau, size="8", weight="bold", color=VIOLETA, font_family=MONO),
                    align="center",
                    width="100%",
                ),
                rx.slider(value=[State.grau], min=1, max=GRAU_MAX, step=1, on_change=State.set_grau, size="3"),
                rx.hstack(rx.text("1 · simples", size="1", color="#94a3b8"), rx.spacer(),
                          rx.text(f"{GRAU_MAX} · complexo", size="1", color="#94a3b8"), width="100%"),
            ),
            rx.box(
                rx.hstack(
                    rx.badge(State.diag_grau["rotulo"], color_scheme=State.diag_grau["cor"], size="3",
                             variant="solid", radius="full"),
                    align="center",
                ),
                rx.text(State.diag_grau["txt"], size="3", margin_top="8px"),
                padding="14px",
                border_radius="14px",
                border="2px dashed #ddd6fe",
                width="100%",
            ),
            rx.grid(
                metrica("MSE treino", State.diag_grau["tr"], g.TREINO),
                metrica("MSE teste", State.diag_grau["te"], g.TESTE),
                columns="2",
                spacing="3",
                width="100%",
            ),
            rx.text(State.diag_grau["eq"], font_family=MONO, size="1", color="#64748b", word_break="break-word"),
            ponto_chave(
                md(
                    "**Viés × variância.** Grau baixo tem **viés alto**: o modelo é rígido e não "
                    "dobra. Grau alto tem **variância alta**: o modelo é tão flexível que segue o ruído "
                    "de cada ponto. Com 10 pontos de treino, o grau 9 passa exatamente por todos "
                    "(erro zero) e mesmo assim prevê muito mal.\n\n"
                    f"Escolha pelo **menor erro de teste** (aqui, grau {MELHOR_GRAU}) ou, melhor "
                    "ainda, por **validação cruzada**."
                ),
                titulo="O dilema central do ML",
                icone="scale",
            ),
        ],
        direita=[
            card(grafico(State.fig_grau, "400px"), padding="10px"),
            card(grafico(State.fig_curva_erros, "340px"), padding="10px"),
        ],
    )


def _cartao_previsao(titulo, icone, cor, rotulo_x, valor_x, faixa, evento, resultado, unidade, fora, aviso, fig, extra=None):
    return card(
        rx.hstack(rx.icon(icone, color=cor), rx.text(titulo, weight="bold", size="4"), spacing="2", align="center"),
        *([extra] if extra is not None else []),
        rx.hstack(
            rx.text(rotulo_x, size="2", color="#64748b"),
            rx.spacer(),
            rx.text(valor_x, size="5", weight="bold", font_family=MONO, color=g.TREINO),
            width="100%",
            margin_top="10px",
        ),
        rx.slider(value=[faixa[3]], min=faixa[0], max=faixa[1], step=faixa[2], on_change=evento, size="3"),
        rx.center(
            rx.vstack(
                rx.text("PREVISÃO", size="1", weight="bold", color="#64748b", letter_spacing="0.1em"),
                rx.hstack(
                    rx.text(resultado, size="8", weight="bold", color=g.RESIDUO, font_family=MONO),
                    rx.text(unidade, size="3", color="#64748b"),
                    align="baseline",
                    spacing="2",
                ),
                align="center",
                spacing="0",
            ),
            padding="12px",
            margin_y="10px",
            border_radius="14px",
            bg="linear-gradient(135deg, #fef2f2, #f5f3ff)",
        ),
        rx.cond(fora == "sim", rx.callout(aviso, icon="triangle-alert", color_scheme="red", size="1")),
        grafico(fig, "340px"),
    )


def e11_previsao() -> rx.Component:
    return duas_colunas(
        esquerda=[
            _cartao_previsao(
                "Imóveis · regressão linear", "house", g.MODELO, "Área do imóvel (m²)", State.prev_lin["x"],
                (10, 280, 1, State.x_lin), State.set_x_lin, State.prev_lin["y"], "R$ mil", State.prev_lin["fora"],
                "Extrapolação: esta área está fora da faixa vista no treino. A reta continua, mas "
                "nada garante que o mundo real também continue.",
                State.fig_prev_lin,
            ),
        ],
        direita=[
            _cartao_previsao(
                "Combustível · regressão polinomial", "fuel", g.TESTE, "Velocidade (km/h)", State.prev_poli["x"],
                (0, 175, 1, State.x_poli), State.set_x_poli, State.prev_poli["y"], "L/100 km",
                State.prev_poli["fora"],
                "Extrapolação com polinômio: fora da faixa de treino, os termos x², x³… crescem muito "
                "rápido e a previsão pode explodir. Teste com grau alto!",
                State.fig_prev_poli,
                extra=rx.hstack(
                    rx.text("Usando grau", size="2", color="#64748b"),
                    rx.badge(State.prev_poli["grau"], size="2", color_scheme="violet"),
                    rx.text("(mude o grau aqui ou na etapa 11)", size="1", color="#94a3b8"),
                    rx.slider(value=[State.grau], min=1, max=GRAU_MAX, step=1, on_change=State.set_grau,
                              size="1", width="120px"),
                    align="center",
                    spacing="2",
                    margin_top="6px",
                    wrap="wrap",
                ),
            ),
        ],
    )


CODIGO_SKLEARN = """from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import r2_score, root_mean_squared_error

X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=42)

# Regressão linear (etapas 4–8)
linear = LinearRegression().fit(X_tr, y_tr)
print(linear.intercept_, linear.coef_)          # β₀, β₁

# Regressão polinomial (etapas 9–11):
# features novas + a mesma regressão linear
poli = make_pipeline(StandardScaler(), PolynomialFeatures(degree=2), LinearRegression())
poli.fit(X_tr, y_tr)

y_pred = poli.predict(X_te)
print(r2_score(y_te, y_pred), root_mean_squared_error(y_te, y_pred))"""


def _resumo_card(icone: str, cor: str, titulo: str, texto: str) -> rx.Component:
    return card(
        rx.hstack(
            rx.center(rx.icon(icone, color="white", size=18), width="36px", height="36px", border_radius="12px", bg=cor),
            rx.text(titulo, weight="bold", size="4", color="#1e1b4b"),
            align="center",
            spacing="3",
        ),
        md(texto),
        padding="16px",
    )


def e12_resumo() -> rx.Component:
    return duas_colunas(
        esquerda=[
            _resumo_card("target", g.MODELO, "O modelo",
                         "ŷ = β₀ + β₁x (reta) ou ŷ = β₀ + β₁x + β₂x² + … (polinômio). Treinar é encontrar os β."),
            _resumo_card("ruler", g.RESIDUO, "O critério",
                         "Minimizar o **MSE** (soma dos erros ao quadrado). Solução exata: **mínimos quadrados**. "
                         "Solução iterativa: **gradiente descendente**."),
            _resumo_card("clipboard-check", g.TESTE, "A avaliação",
                         "Sempre em dados de **teste**. Use **R²** (fração explicada), **RMSE** e **MAE** "
                         "(erro na unidade de y). Olhe o **gráfico de resíduos**."),
            _resumo_card("triangle-alert", "#dc2626", "Armadilhas",
                         "- **Extrapolar** fora da faixa de treino\n"
                         "- **Outliers** puxam a reta (o erro é elevado ao quadrado!)\n"
                         "- **Overfitting** com grau alto\n"
                         "- Variáveis muito correlacionadas entre si (**multicolinearidade**)\n"
                         "- Correlação **não é** causalidade"),
            _resumo_card("compass", g.MEDIA, "Próximos passos",
                         "**Regressão múltipla** (várias features) · **Ridge e Lasso** (regularização contra "
                         "overfitting) · **validação cruzada** · e, no mapa, **Regressão Logística**, a "
                         "\"regressão\" que classifica."),
        ],
        direita=[
            card(
                rx.hstack(rx.icon("code", color=VIOLETA), rx.text("O mesmo, em scikit-learn", weight="bold", size="4"),
                          spacing="2", align="center"),
                rx.box(rx.code_block(CODIGO_SKLEARN, language="python", show_line_numbers=True, font_size="13px"),
                       overflow_x="auto", width="100%"),
            ),
            ponto_chave(
                md(
                    "A regressão linear tem mais de **200 anos** (veja a história na barra lateral) e ainda "
                    "é o **primeiro modelo a testar** em qualquer problema numérico: rápida, interpretável "
                    "e a referência para saber se um modelo complexo realmente vale a pena."
                ),
                titulo="Para lembrar",
                icone="star",
            ),
        ],
    )


AULA = Aula(
    titulo="Regressão Linear e Polinomial",
    trilha="MACHINE LEARNING · SUPERVISIONADO · REGRESSÃO",
    historia=LINHA_DO_TEMPO,
    historia_subtitulo="Mais de 200 anos entre a órbita dos cometas e os modelos de IA atuais.",
    etapas=[
        Etapa(
            "O problema", "rocket",
            "O que é regressão?",
            "Prever um número a partir de outros números, aprendendo com exemplos que já têm a resposta certa.",
            e0_problema,
        ),
        Etapa(
            "Dados de entrada", "database",
            "Os dados de entrada",
            "Todo modelo começa com uma tabela de exemplos. Escolha o cenário que vamos estudar.",
            e1_dados,
        ),
        Etapa(
            "Treino × teste", "split",
            "Separando treino e teste",
            "Guardamos uma parte dos dados para depois. É assim que se descobre se o modelo aprendeu ou só decorou.",
            e2_split,
        ),
        Etapa(
            "O modelo", "trending-up",
            "O modelo: uma reta",
            "A regressão linear supõe que y cresce (ou diminui) em linha reta com x. Só há dois números a descobrir.",
            e3_modelo,
        ),
        Etapa(
            "Medindo o erro", "ruler",
            "Medindo o erro",
            "Para dizer que uma reta é melhor que outra, precisamos de um número que meça o quanto ela erra.",
            e4_erro,
        ),
        Etapa(
            "Mínimos quadrados", "calculator",
            "Mínimos quadrados: a solução exata",
            "Em vez de tentar no escuro, derivamos o MSE, igualamos a zero e chegamos a uma fórmula fechada (Legendre, 1805).",
            e5_minimos_quadrados,
        ),
        Etapa(
            "Gradiente descendente", "mountain",
            "Gradiente descendente: aprendendo passo a passo",
            "O mesmo resultado, por outro caminho: começar com um chute e corrigir aos poucos na direção que reduz o erro.",
            e6_gradiente,
        ),
        Etapa(
            "Resultado", "trophy",
            "Resultado e avaliação",
            "Hora da prova: abrimos o cadeado dos dados de teste e comparamos com o que o modelo previu.",
            e7_resultado,
        ),
        Etapa(
            "Quando a reta não basta", "circle-alert",
            "Quando a reta não basta",
            "Alguns fenômenos são curvos. Forçar uma reta neles gera um erro que nenhum ajuste de β corrige.",
            e8_reta_nao_basta,
        ),
        Etapa(
            "Features polinomiais", "sigma",
            "O truque: features polinomiais",
            "Em vez de inventar um algoritmo novo, inventamos colunas novas: x², x³… e usamos a mesma regressão linear.",
            e9_features,
        ),
        Etapa(
            "Escolhendo o grau", "sliders-horizontal",
            "Escolhendo o grau: underfitting × overfitting",
            "Grau maior sempre erra menos no treino. Mas o objetivo é acertar dados novos.",
            e10_grau,
        ),
        Etapa(
            "Faça uma previsão", "wand-sparkles",
            "Faça uma previsão",
            "Para isso o modelo existe: dar uma resposta para um x que ele nunca viu.",
            e11_previsao,
        ),
        Etapa(
            "Resumo", "graduation-cap",
            "Resumo",
            "O que levar desta aula, as armadilhas mais comuns e o código equivalente em scikit-learn.",
            e12_resumo,
        ),
    ],
)
