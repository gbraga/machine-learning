# Regressão Logística: exemplo didático interativo

Aula em etapas navegáveis (Voltar/Avançar, trilha clicável, setas ← →) com sidebar de história.
Construída com o design system [`ml_didatico`](../../../_design_system/README.md).

## Como rodar

Na pasta `exemplos/` (ambiente compartilhado com o design system):

```bash
uv venv --python 3.12 .venv                                   # só na primeira vez
uv pip install --python .venv/bin/python -r requirements.txt  # só na primeira vez
./rodar.sh 01-supervisionado/02-classificacao/01-regressao-logistica   # http://localhost:3000
```

## Os conjuntos de dados

Todos são sintéticos, com semente fixa, escolhidos por busca para mostrar um fenômeno
(veja os comentários em [`logistica/algoritmo.py`](logistica/algoritmo.py)).

| Conjunto | Variáveis → classe | Treino / teste | O que ele mostra |
|---|---|---|---|
| 🎓 Aprovação | horas de estudo → aprovado | 18 / 6 | sobreposição entre 4 e 6 h; um aluno de 24 h entorta a reta da regressão linear |
| 📧 Spam | palavras suspeitas/100 e % de maiúsculas → spam | 40 / 20 | fronteira reta com 90% no teste, com 1 falso positivo e 1 falso negativo |
| 🏭 Qualidade | diâmetro e peso → peça aprovada | 50 / 20 | aprovadas formam um disco: a reta falha (45%), distâncias ao centro² acertam 90% |

## As etapas

| # | Etapa | O que você vê / faz |
|---|---|---|
| 1 | O problema | Classificar = prever uma categoria, via probabilidade. Fluxo e-mail → σ(z) → P(spam) → classe |
| 2 | Dados de entrada | Tabela e gráfico dos dois conjuntos (seletor); a região de mistura entre as classes |
| 3 | Treino × teste | 6 alunos com a resposta escondida (◇ "?") |
| 4 | Por que não uma reta? | Regressão linear em 0/1; adicione o aluno de 24 h e veja o corte andar e os acertos caírem (16 → 12 de 18) |
| 5 | A sigmoide | Sliders β₀ e β₁ movem a curva em S; botão "Revelar o melhor ajuste" |
| 6 | Medindo o erro | Log-loss ao vivo, a distância de cada aluno à curva, o custo por aluno e por que não usar erro quadrático |
| 7 | Gradiente descendente | Animação do treino (α = 0,1 / 0,5 / 2), curva e log-loss caindo até o mínimo |
| 8 | Lendo os coeficientes | Log das chances é uma reta; +1 hora multiplica as chances por e^β₁ ≈ 3; cálculo passo a passo |
| 9 | Duas variáveis | Filtro de spam: o mapa de probabilidade e a fronteira reta se formando a cada iteração |
| 10 | Resultado no teste | Matriz de confusão, acurácia, precisão e recall; erros marcados com anéis vermelhos |
| 11 | Escolhendo o limiar | Slider do limiar: a fronteira desliza, a matriz muda, curva precisão × recall |
| 12 | Fronteira curva | Peças em disco: modelo linear (underfitting) × features quadráticas (elipse) |
| 13 | Faça uma previsão | Sliders de um e-mail novo → z → σ(z) → classe, com a ★ no mapa |
| 14 | Resumo | Modelo, critério, treino, avaliação, armadilhas e o código em scikit-learn |

## Estrutura

```
logistica/
├── algoritmo.py   sigmoide, log-loss, gradiente descendente, Newton (referência), métricas e os 3 conjuntos
├── state.py       State(EstadoAula): controles e valores calculados de cada etapa
├── graficos.py    curva em S, reta 0/1, mapa de probabilidade + fronteira, custo, precisão × recall
├── conteudo.py    as 14 etapas + matriz de confusão (componente local)
├── historia.py    linha do tempo: Verhulst, Pearl & Reed, Berkson, Cox, Nelder & Wedderburn, McFadden
└── logistica.py   app = criar_app(AULA, State)
```
