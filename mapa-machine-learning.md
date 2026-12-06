# Mapa de Machine Learning

> Leitura da esquerda para a direita: **IA → ML → Tipos de aprendizado → Famílias → Algoritmos**.
> Cores: 🟡 Supervisionado · 🟠 Não supervisionado · 🔴 Por reforço · 🟢 Semi-supervisionado · 🔵 Deep Learning.

```mermaid
flowchart LR
    %% ============ RAIZ ============
    AI["🧠 <b>Inteligência Artificial</b><br/>Sistemas que realizam tarefas que<br/>exigiriam inteligência humana"]
    ML["📊 <b>Machine Learning</b><br/>Algoritmos que aprendem padrões a partir<br/>de dados, sem programação explícita de regras"]
    DL["🕸️ <b>Deep Learning</b><br/>Redes neurais com muitas camadas para<br/>grandes volumes de dados não estruturados"]
    TIPOS{{"<b>Tipos de aprendizado</b><br/>(como o modelo aprende)"}}

    AI --> ML
    ML --> TIPOS
    ML --> DL
    DL -. "pode ser usado em<br/>todos os tipos" .-> TIPOS

    %% ============ SUPERVISIONADO ============
    SUP["<b>Supervisionado</b><br/>Treina com dados rotulados<br/>(entrada → resposta correta)"]
    TIPOS --> SUP

    SUP_REG["<b>Regressão</b><br/>prevê um número contínuo"]
    SUP_CLA["<b>Classificação</b><br/>prevê uma categoria"]
    SUP_AMB["<b>Regressão e Classificação</b><br/>servem para os dois"]
    SUP --> SUP_REG & SUP_CLA & SUP_AMB

    S1["<b>Regressão Linear e Polinomial</b><br/>Ex.: preço de um imóvel, demanda de vendas"]
    S2["<b>Regressão Logística</b><br/>Probabilidade de pertencer a uma classe<br/>Ex.: e-mail é spam?"]
    S3["<b>Naive Bayes</b><br/>Probabilidades condicionais, assume variáveis<br/>independentes. Ótimo para texto"]
    S4["<b>Árvores de Decisão / Random Forest</b><br/>Regras em ramificações; a floresta combina<br/>várias árvores para reduzir erros"]
    S5["<b>Gradient Boosting</b> (XGBoost, LightGBM)<br/>Árvores em sequência, cada uma corrige<br/>os erros da anterior"]
    S6["<b>SVM</b><br/>Hiperplano com a maior margem<br/>entre as classes"]
    S7["<b>KNN</b><br/>Decide pelos k vizinhos<br/>mais próximos"]
    SUP_REG --> S1
    SUP_CLA --> S2 & S3
    SUP_AMB --> S4 & S5 & S6 & S7

    %% ============ NÃO SUPERVISIONADO ============
    NSUP["<b>Não supervisionado</b><br/>Dados sem rótulo: descobre<br/>estruturas e padrões ocultos"]
    TIPOS --> NSUP

    N_CLU["<b>Clusterização</b><br/>agrupa itens parecidos"]
    N_RED["<b>Redução de dimensionalidade</b><br/>comprime variáveis"]
    N_ASS["<b>Associação</b><br/>regras de co-ocorrência"]
    NSUP --> N_CLU & N_RED & N_ASS

    N1["<b>K-Means</b> · <b>Hierárquica</b> · <b>DBSCAN</b><br/>Ex.: segmentação de clientes"]
    N2["<b>PCA</b> · t-SNE · UMAP<br/>Mantém a informação mais relevante<br/>com menos variáveis"]
    N3["<b>Apriori</b> · FP-Growth<br/>Ex.: produtos comprados juntos<br/>(sistemas de recomendação)"]
    N_CLU --> N1
    N_RED --> N2
    N_ASS --> N3

    %% ============ POR REFORÇO ============
    RL["<b>Por reforço</b><br/>Agente aprende por tentativa e erro,<br/>recebendo recompensas e penalidades.<br/>Ex.: robótica, carros autônomos, jogos"]
    TIPOS --> RL

    R_VAL["<b>Baseados em valor</b><br/>aprendem quanto vale<br/>cada ação em cada estado"]
    R_POL["<b>Baseados em política</b><br/>aprendem diretamente<br/>qual ação tomar"]
    R_AC["<b>Actor-Critic</b><br/>combina valor + política"]
    RL --> R_VAL & R_POL & R_AC

    R1["<b>Q-Learning</b> · <b>SARSA</b><br/>Tabela de valores estado→ação"]
    R2["<b>DQN</b> (Deep Q-Network)<br/>Q-Learning com rede neural"]
    R3["<b>Policy Gradient / REINFORCE</b><br/>Ajusta a política na direção<br/>que aumenta a recompensa"]
    R4["<b>A2C / A3C</b> · <b>PPO</b><br/>PPO é usado no ajuste fino<br/>de LLMs (RLHF)"]
    R_VAL --> R1 & R2
    R_POL --> R3
    R_AC --> R4

    %% ============ SEMI-SUPERVISIONADO ============
    SEMI["<b>Semi-supervisionado</b><br/>Poucos dados rotulados + muitos<br/>não rotulados. Útil quando rotular é caro<br/>Ex.: imagens médicas, fala"]
    TIPOS --> SEMI

    M1["<b>Self-training / Pseudo-labeling</b><br/>Modelo rotula os dados não rotulados<br/>em que tem mais confiança e retreina"]
    M2["<b>Co-training</b><br/>Dois modelos com visões diferentes<br/>dos dados ensinam um ao outro"]
    M3["<b>Label Propagation / Spreading</b><br/>Rótulos se espalham em um grafo<br/>de similaridade entre os pontos"]
    M4["<b>S3VM</b> (SVM semi-supervisionado)<br/>Margem passa por regiões<br/>com poucos dados"]
    SEMI --> M1 & M2 & M3 & M4

    %% ============ DEEP LEARNING ============
    D1["<b>MLP</b> (Perceptron multicamadas)<br/>Rede densa básica, dados tabulares"]
    D2["<b>CNN</b> (Redes convolucionais)<br/>Imagens e visão computacional"]
    D3["<b>RNN / LSTM / GRU</b><br/>Sequências e séries temporais"]
    D4["<b>Transformers</b><br/>Mecanismo de atenção. Base dos LLMs<br/>(GPT, Claude, BERT)"]
    D5["<b>Autoencoders</b><br/>Comprimem e reconstroem dados.<br/>Detecção de anomalias"]
    D6["<b>GANs</b> · <b>Modelos de Difusão</b><br/>Geração de imagens e dados sintéticos"]
    DL --> D1 & D2 & D3 & D4 & D5 & D6

    %% ============ ESTILOS ============
    classDef raiz fill:#1f2937,stroke:#111827,color:#fff,stroke-width:2px
    classDef tipos fill:#e5e7eb,stroke:#374151,color:#111,stroke-width:2px
    classDef sup fill:#fde68a,stroke:#b45309,color:#111
    classDef supHead fill:#facc15,stroke:#92400e,color:#111,stroke-width:2px
    classDef nsup fill:#fdba74,stroke:#c2410c,color:#111
    classDef nsupHead fill:#f97316,stroke:#9a3412,color:#111,stroke-width:2px
    classDef rl fill:#fca5a5,stroke:#b91c1c,color:#111
    classDef rlHead fill:#dc2626,stroke:#7f1d1d,color:#fff,stroke-width:2px
    classDef semi fill:#bbf7d0,stroke:#15803d,color:#111
    classDef semiHead fill:#22c55e,stroke:#14532d,color:#111,stroke-width:2px
    classDef dl fill:#bfdbfe,stroke:#1d4ed8,color:#111
    classDef dlHead fill:#3b82f6,stroke:#1e3a8a,color:#fff,stroke-width:2px

    class AI,ML raiz
    class TIPOS tipos
    class SUP supHead
    class SUP_REG,SUP_CLA,SUP_AMB,S1,S2,S3,S4,S5,S6,S7 sup
    class NSUP nsupHead
    class N_CLU,N_RED,N_ASS,N1,N2,N3 nsup
    class RL rlHead
    class R_VAL,R_POL,R_AC,R1,R2,R3,R4 rl
    class SEMI semiHead
    class M1,M2,M3,M4 semi
    class DL dlHead
    class D1,D2,D3,D4,D5,D6 dl
```
