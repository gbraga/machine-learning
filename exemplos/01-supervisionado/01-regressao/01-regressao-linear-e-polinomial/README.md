# Regressão Linear e Polinomial: exemplo didático interativo

Aplicação em [Reflex](https://reflex.dev) que explica o algoritmo em **13 etapas navegáveis**
(botões Voltar/Avançar, trilha clicável ou as setas ← → do teclado), com uma **barra lateral
de história** (autores, artigos originais e Wikipédia).

## Como rodar

Na pasta `exemplos/` (ambiente compartilhado com o design system):

```bash
uv venv --python 3.12 .venv                                   # só na primeira vez
uv pip install --python .venv/bin/python -r requirements.txt  # só na primeira vez
./rodar.sh 01-supervisionado/01-regressao/01-regressao-linear-e-polinomial   # http://localhost:3000
```

Na primeira execução o Reflex baixa as dependências do frontend, o que leva um ou dois minutos.

## As etapas

| # | Etapa | O que você vê / faz |
|---|---|---|
| 1 | O problema | O que é regressão; y = f(x) + ε |
| 2 | Dados de entrada | Tabela e gráfico; escolha entre **imóveis** (linear) e **combustível** (curvo) |
| 3 | Treino × teste | Divisão 75/25; a resposta do teste fica "trancada" |
| 4 | O modelo | ŷ = β₀ + β₁x; **sliders** para ajustar a reta à mão |
| 5 | Medindo o erro | Resíduos em vermelho, MSE ao vivo e nota do seu chute |
| 6 | Mínimos quadrados | A conta exata em 5 passos, com os números reais |
| 7 | Gradiente descendente | Animação iteração a iteração; 4 taxas de aprendizado (inclusive uma que diverge) |
| 8 | Resultado | R², RMSE e MAE no teste; interpretação de β₁ |
| 9 | Quando a reta não basta | Gráfico de resíduos em "U" (underfitting) |
| 10 | Features polinomiais | A matriz [x, x², x³]: continua sendo regressão *linear* |
| 11 | Escolhendo o grau | Slider de grau 1–9; curva de erro treino × teste; overfitting |
| 12 | Faça uma previsão | Previsão ao vivo e alerta de extrapolação |
| 13 | Resumo | Pontos-chave, armadilhas e o código equivalente em scikit-learn |

## Estrutura do código

Layout, navegação, sidebar, cores e componentes vêm do design system
[`ml_didatico`](../../../_design_system/README.md). Este exemplo só descreve a aula:

```
regressao/
├── algoritmo.py   # matemática pura (NumPy): dados, mínimos quadrados, gradiente, polinômio
├── graficos.py    # figuras Plotly sobre os helpers e as cores do design system
├── historia.py    # linha do tempo da barra lateral (autores e links verificados)
├── state.py       # State(EstadoAula): controles e valores calculados
├── conteudo.py    # as 13 etapas + AULA (títulos, ícones, trilha)
└── regressao.py   # app = criar_app(AULA, State)
```

A matemática foi implementada sem scikit-learn, para que cada número na tela venha de uma
linha de código legível em `algoritmo.py`. Os dados são sintéticos e gerados com semente fixa,
então os resultados são sempre os mesmos.
