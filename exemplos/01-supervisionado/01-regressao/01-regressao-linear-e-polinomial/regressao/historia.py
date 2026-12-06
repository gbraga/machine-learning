"""Linha do tempo da regressão linear e polinomial (conteúdo da sidebar)."""

LINHA_DO_TEMPO: list[dict] = [
    {
        "ano": "1805",
        "autor": "Adrien-Marie Legendre",
        "titulo": "Publica o Método dos Mínimos Quadrados",
        "texto": (
            "No apêndice de um livro sobre órbitas de cometas, Legendre propõe "
            "escolher a curva que minimiza a soma dos quadrados dos erros. "
            "É a primeira publicação do método que esta aplicação mostra na etapa 6."
        ),
        "links": [
            ("Livro original (1805) — archive.org", "https://archive.org/details/nouvellesmthode00legegoog"),
            ("Legendre — Wikipédia", "https://pt.wikipedia.org/wiki/Adrien-Marie_Legendre"),
        ],
    },
    {
        "ano": "1809",
        "autor": "Carl Friedrich Gauss",
        "titulo": "A disputa da prioridade e a ligação com a curva normal",
        "texto": (
            "Em Theoria Motus Corporum Coelestium, Gauss afirma usar o método desde "
            "1795 (com ele havia previsto onde reencontrar o asteroide Ceres, em 1801). "
            "Ele mostra que, se os erros seguem a distribuição normal, os mínimos "
            "quadrados dão a estimativa mais provável."
        ),
        "links": [
            ("Stigler (1981) — Gauss and the Invention of Least Squares", "https://doi.org/10.1214/aos/1176345451"),
            ("Gauss — Wikipédia", "https://pt.wikipedia.org/wiki/Carl_Friedrich_Gauss"),
        ],
    },
    {
        "ano": "1815",
        "autor": "Joseph Diez Gergonne",
        "titulo": "Primeira regressão polinomial",
        "texto": (
            "Gergonne aplica os mínimos quadrados para ajustar polinômios e discute "
            "como escolher onde coletar os dados: considerado o primeiro desenho de "
            "experimento para regressão polinomial."
        ),
        "links": [
            ("Artigo (tradução de 1974) — Historia Mathematica", "https://doi.org/10.1016/0315-0860(74)90034-2"),
            ("Stigler (1974) — comentário sobre o artigo", "https://doi.org/10.1016/0315-0860(74)90033-0"),
        ],
    },
    {
        "ano": "1821",
        "autor": "Gauss (e Markov, 1900)",
        "titulo": "Por que mínimos quadrados? O teorema de Gauss–Markov",
        "texto": (
            "Gauss prova, sem precisar supor erros normais, que os mínimos quadrados "
            "dão o estimador linear não viesado de menor variância. Andrei Markov "
            "retoma o resultado depois, e o teorema passa a levar os dois nomes."
        ),
        "links": [
            ("Teorema de Gauss–Markov — Wikipedia", "https://en.wikipedia.org/wiki/Gauss%E2%80%93Markov_theorem"),
        ],
    },
    {
        "ano": "1847",
        "autor": "Augustin-Louis Cauchy",
        "titulo": "Gradiente descendente",
        "texto": (
            "Cauchy propõe resolver sistemas de equações dando pequenos passos na "
            "direção em que a função mais diminui. É a ideia da etapa 7, e é o "
            "mesmo princípio que treina as redes neurais de hoje."
        ),
        "links": [
            ("Gradiente descendente — Wikipedia", "https://en.wikipedia.org/wiki/Gradient_descent"),
            ("Cauchy — Wikipédia", "https://pt.wikipedia.org/wiki/Augustin-Louis_Cauchy"),
        ],
    },
    {
        "ano": "1886",
        "autor": "Francis Galton",
        "titulo": "Nasce o nome “regressão”",
        "texto": (
            "Estudando a altura de pais e filhos, Galton nota que filhos de pais muito "
            "altos tendem a ser mais baixos que os pais: as medidas “regridem” para "
            "a média. O nome do fenômeno acabou batizando a técnica inteira."
        ),
        "links": [
            ("Artigo original (1886) — PDF", "https://pdf.galton.org/essays/1880-1889/galton-1886-jaigi-regression-stature.pdf"),
            ("Regressão à média — Wikipedia", "https://en.wikipedia.org/wiki/Regression_toward_the_mean"),
        ],
    },
    {
        "ano": "1896–1897",
        "autor": "Karl Pearson e Udny Yule",
        "titulo": "Correlação e regressão múltipla",
        "texto": (
            "Pearson formaliza o coeficiente de correlação; Yule liga a regressão de "
            "Galton aos mínimos quadrados e a estende para várias variáveis de entrada."
        ),
        "links": [
            ("Karl Pearson — Wikipedia", "https://en.wikipedia.org/wiki/Karl_Pearson"),
            ("Udny Yule — Wikipedia", "https://en.wikipedia.org/wiki/Udny_Yule"),
        ],
    },
    {
        "ano": "1918",
        "autor": "Kirstine Smith",
        "titulo": "Desenho ótimo para regressão polinomial",
        "texto": (
            "A estatística dinamarquesa publica na Biometrika um estudo sobre a "
            "precisão de polinômios ajustados, marco inicial da teoria de desenho "
            "ótimo de experimentos."
        ),
        "links": [
            ("Artigo (1918) — Zenodo", "https://zenodo.org/record/1431591"),
            ("Kirstine Smith — Wikipedia", "https://en.wikipedia.org/wiki/Kirstine_Smith"),
        ],
    },
    {
        "ano": "1922–1925",
        "autor": "Ronald A. Fisher",
        "titulo": "Inferência sobre os coeficientes",
        "texto": (
            "Fisher deriva as distribuições amostrais dos coeficientes, o que permite "
            "testar se um β é estatisticamente diferente de zero (testes t e F)."
        ),
        "links": [
            ("Ronald Fisher — Wikipédia", "https://pt.wikipedia.org/wiki/Ronald_Fisher"),
        ],
    },
    {
        "ano": "1970",
        "autor": "Arthur Hoerl e Robert Kennard",
        "titulo": "Ridge: domando o overfitting",
        "texto": (
            "Somam ao erro uma penalidade sobre o tamanho dos coeficientes. Isso "
            "estabiliza modelos como o polinômio de grau alto da etapa 11."
        ),
        "links": [
            ("Artigo (Technometrics, 1970)", "https://doi.org/10.1080/00401706.1970.10488634"),
            ("Ridge regression — Wikipedia", "https://en.wikipedia.org/wiki/Ridge_regression"),
        ],
    },
    {
        "ano": "1996",
        "autor": "Robert Tibshirani",
        "titulo": "Lasso: regularização que seleciona variáveis",
        "texto": (
            "Troca a penalidade quadrática do Ridge por uma em valor absoluto, o que "
            "zera os coeficientes inúteis e faz o modelo escolher as próprias features."
        ),
        "links": [
            ("Artigo (JRSS B, 1996)", "https://doi.org/10.1111/j.2517-6161.1996.tb02080.x"),
            ("Lasso — Wikipedia", "https://en.wikipedia.org/wiki/Lasso_(statistics)"),
        ],
    },
    {
        "ano": "Hoje",
        "autor": "scikit-learn, statsmodels…",
        "titulo": "Base de todo o Machine Learning",
        "texto": (
            "A regressão linear continua sendo o primeiro modelo a testar: rápida, "
            "interpretável e a referência para comparar modelos complexos. Uma rede "
            "neural sem funções de ativação é, no fundo, uma regressão linear."
        ),
        "links": [
            ("scikit-learn — Linear Models", "https://scikit-learn.org/stable/modules/linear_model.html"),
            ("Regressão linear — Wikipédia", "https://pt.wikipedia.org/wiki/Regress%C3%A3o_linear"),
            ("Regressão polinomial — Wikipedia", "https://en.wikipedia.org/wiki/Polynomial_regression"),
            ("Mínimos quadrados — Wikipédia", "https://pt.wikipedia.org/wiki/M%C3%A9todo_dos_m%C3%ADnimos_quadrados"),
        ],
    },
]
