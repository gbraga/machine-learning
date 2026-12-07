# Exemplos didáticos

Um exemplo por algoritmo, seguindo os ramos do [mapa de Machine Learning](../mapa-machine-learning.md).
Todos usam o mesmo layout e a mesma navegação, fornecidos pelo design system
[`ml_didatico`](_design_system/README.md).

## Rodar um exemplo

```bash
cd exemplos
uv venv --python 3.12 .venv                                   # só na primeira vez
uv pip install --python .venv/bin/python -r requirements.txt  # só na primeira vez
./rodar.sh 01-supervisionado/01-regressao/01-regressao-linear-e-polinomial
```

## Criar um exemplo novo

Peça ao Claude Code (a skill [`criar-exemplo-ml`](../.claude/skills/criar-exemplo-ml/SKILL.md)
conduz o processo) ou gere o esqueleto à mão:

```bash
.venv/bin/python -m ml_didatico.novo <pasta> --app <nome> --titulo "<Título>" --trilha "<CAMINHO NO MAPA>"
```

## Estrutura

```
exemplos/
├── _design_system/                             design system (pacote ml_didatico)
├── _template/                                  template executável e vitrine dos componentes
├── rodar.sh                                    roda um exemplo com hot reload do design system
├── requirements.txt                            ambiente único de todos os exemplos
├── 01-supervisionado/
│   ├── 01-regressao/
│   │   └── 01-regressao-linear-e-polinomial/   ✅ pronto
│   ├── 02-classificacao/
│   │   ├── 01-regressao-logistica/             ✅ pronto
│   │   └── (Naive Bayes)
│   └── 03-regressao-e-classificacao/           (Árvores/Random Forest, Gradient Boosting, SVM, KNN)
├── 02-nao-supervisionado/
│   ├── 01-clusterizacao/                       (K-Means, Hierárquica, DBSCAN)
│   ├── 02-reducao-de-dimensionalidade/         (PCA, t-SNE, UMAP)
│   └── 03-associacao/                          (Apriori, FP-Growth)
├── 03-por-reforco/
│   ├── 01-baseados-em-valor/                   (Q-Learning, SARSA, DQN)
│   ├── 02-baseados-em-politica/                (REINFORCE)
│   └── 03-actor-critic/                        (A2C, PPO)
├── 04-semi-supervisionado/                     (Self-training, Co-training, Label Propagation, S3VM)
└── 05-deep-learning/                           (MLP, CNN, RNN/LSTM, Transformers, Autoencoders, GANs)
```
