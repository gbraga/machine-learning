# Exemplos didáticos

Um exemplo por algoritmo, seguindo os ramos do [mapa de Machine Learning](../mapa-machine-learning.md).

```
exemplos/
├── 01-supervisionado/
│   ├── 01-regressao/
│   │   └── 01-regressao-linear-e-polinomial/   ✅ pronto
│   ├── 02-classificacao/                       (Regressão Logística, Naive Bayes)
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

Cada exemplo é um app [Reflex](https://reflex.dev) independente, com o próprio `README.md`,
`requirements.txt` e ambiente virtual.
