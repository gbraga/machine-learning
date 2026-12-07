"""Linha do tempo da sidebar.

Links verificados (abertos) em 06/12/2026. Os DOIs da PNAS, da Taylor & Francis e do JSTOR
bloqueiam robôs (403), mas foram mantidos por serem o identificador oficial do artigo.
"""

from ml_didatico import Marco

LINHA_DO_TEMPO: list[Marco] = [
    {
        "ano": "1838–1845",
        "autor": "Pierre-François Verhulst",
        "titulo": "Nasce a curva logística",
        "texto": "O matemático belga propõe um modelo de crescimento populacional que acelera no começo e "
                 "desacelera ao se aproximar de um teto. Em 1845 ele batiza a curva em S de “logistique”. "
                 "É a mesma sigmoide que, um século depois, vai virar probabilidade.",
        "links": [
            ("Pierre François Verhulst — Wikipedia", "https://en.wikipedia.org/wiki/Pierre_Fran%C3%A7ois_Verhulst"),
            ("Função logística — Wikipédia", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_log%C3%ADstica"),
        ],
    },
    {
        "ano": "1920",
        "autor": "Raymond Pearl e Lowell Reed",
        "titulo": "A curva é redescoberta",
        "texto": "Sem conhecer Verhulst, os dois ajustam a mesma curva à população dos Estados Unidos desde "
                 "1790. O trabalho populariza a função logística entre biólogos e estatísticos.",
        "links": [
            ("Artigo original (PNAS, DOI)", "https://doi.org/10.1073/pnas.6.6.275"),
            ("J. S. Cramer — The Origins of Logistic Regression (2002)", "https://papers.tinbergen.nl/02119.pdf"),
        ],
    },
    {
        "ano": "1944",
        "autor": "Joseph Berkson",
        "titulo": "O “logit”",
        "texto": "Em bioensaios (que dose de um remédio mata metade das cobaias?), Berkson usa a logística "
                 "para modelar respostas sim/não e cunha o termo logit para ln(p/(1 − p)), o log das chances. "
                 "Ele passa anos defendendo o logit contra o rival da época, o probit.",
        "links": [
            ("Artigo original (JASA, DOI)", "https://doi.org/10.1080/01621459.1944.10500699"),
            ("Joseph Berkson — Wikipedia", "https://en.wikipedia.org/wiki/Joseph_Berkson"),
            ("Logit — Wikipedia", "https://en.wikipedia.org/wiki/Logit"),
        ],
    },
    {
        "ano": "1958",
        "autor": "David Cox",
        "titulo": "A regressão logística",
        "texto": "Em “The Regression Analysis of Binary Sequences”, Cox trata o log das chances como uma "
                 "combinação linear de variáveis explicativas e estima os coeficientes por máxima "
                 "verossimilhança. É o modelo desta aula.",
        "links": [
            ("Artigo original (JRSS B, DOI)", "https://doi.org/10.1111/j.2517-6161.1958.tb00292.x"),
            ("David Cox — Wikipedia", "https://en.wikipedia.org/wiki/David_Cox_(statistician)"),
            ("Regressão logística — Wikipédia", "https://pt.wikipedia.org/wiki/Regress%C3%A3o_log%C3%ADstica"),
        ],
    },
    {
        "ano": "1972",
        "autor": "John Nelder e Robert Wedderburn",
        "titulo": "Modelos lineares generalizados",
        "texto": "Os GLMs unificam a regressão linear, a logística e a de Poisson: um preditor linear, uma "
                 "função de ligação (o logit, no nosso caso) e um único algoritmo de ajuste (mínimos "
                 "quadrados reponderados, a versão estatística do método de Newton).",
        "links": [
            ("Artigo original (JRSS A, DOI)", "https://doi.org/10.2307/2344614"),
            ("Generalized linear model — Wikipedia", "https://en.wikipedia.org/wiki/Generalized_linear_model"),
        ],
    },
    {
        "ano": "1974",
        "autor": "Daniel McFadden",
        "titulo": "Logit para escolhas com várias opções",
        "texto": "McFadden estende o modelo a escolhas entre várias alternativas (ônibus, carro ou trem?) "
                 "com o logit condicional, base da econometria de escolha discreta. Recebe o Nobel de "
                 "Economia em 2000, junto com James Heckman.",
        "links": [
            ("Daniel McFadden — Wikipedia", "https://en.wikipedia.org/wiki/Daniel_McFadden"),
        ],
    },
    {
        "ano": "Hoje",
        "autor": "Redes neurais",
        "titulo": "Sigmoide, softmax e entropia cruzada",
        "texto": "A última camada de um classificador neural é, essencialmente, uma regressão logística: "
                 "a sigmoide (duas classes) ou a softmax (várias), treinadas com a mesma entropia cruzada "
                 "(log-loss) desta aula.",
        "links": [
            ("Softmax function — Wikipedia", "https://en.wikipedia.org/wiki/Softmax_function"),
            ("Cross-entropy — Wikipedia", "https://en.wikipedia.org/wiki/Cross-entropy"),
            ("Logistic regression — Wikipedia", "https://en.wikipedia.org/wiki/Logistic_regression"),
        ],
    },
]
