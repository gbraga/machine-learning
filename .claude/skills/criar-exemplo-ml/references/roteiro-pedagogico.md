# Roteiro pedagógico de uma aula

Todas as aulas seguem o mesmo arco, para que o aluno sempre saiba onde está. Adapte as etapas
do meio ao algoritmo; as de abertura e fechamento são fixas.

## O arco

| Fase | Etapa | Pergunta que responde | Visual típico | Controle típico |
|---|---|---|---|---|
| **Abertura** | O problema | Que tipo de pergunta este algoritmo responde? | `fluxo(...)` entrada → modelo → saída + `formula` da ideia | — |
| | Dados de entrada | Como são os dados? | `tabela` + dispersão `COR["neutro"]` | `seletor` de dataset |
| | Treino × teste¹ | Como saberemos se aprendeu? | pontos de treino 🔵 e teste ◇🟠 com "?" | — |
| **Núcleo** | O modelo | Qual é a forma da resposta? | `formula` + gráfico com o modelo manual | `slider_param` nos parâmetros |
| | Medindo o erro / o critério | O que é uma resposta "boa"? | erros visíveis (`segmentos`), métrica ao vivo | os mesmos sliders + "revelar ótimo" |
| | Como o algoritmo decide/treina | Qual é o mecanismo? | `passo_calculo` com números reais, ou animação | `player_iteracoes` |
| | Variações / hiperparâmetro | O que muda o comportamento? | curva treino × teste, fronteiras lado a lado | `slider_rotulado` (k, grau, profundidade…) |
| **Avaliação** | Resultado | Funcionou em dados novos? | `metrica` de treino vs teste, teste revelado | — |
| | Limites | Quando o algoritmo falha? | caso em que ele quebra (dados curvos, classes não separáveis…) | `banner_cenario` |
| **Fechamento** | Faça uma previsão | Como uso na prática? | ★ previsão no gráfico + `destaque_resultado` | slider da entrada |
| | Resumo | O que levar? | `cartao_resumo` (modelo, critério, avaliação, armadilhas, próximos passos) + `cartao_codigo` | — |

¹ Em algoritmos não supervisionados, troque por "O que significa um bom agrupamento/redução?". Em
aprendizado por reforço, por "O ambiente: estados, ações e recompensas".

## Regras de escrita

- **Título** da etapa: afirmação ou pergunta curta ("Medindo o erro", "Quando a reta não basta").
- **Subtítulo**: uma frase dizendo o que o aluno vai entender, sem jargão.
- **Texto da esquerda**: no máximo ~80 palavras por card. Negrito só no conceito central.
- **Analogia** antes da matemática quando o conceito é abstrato (gradiente = descer a montanha no nevoeiro).
- **"Por quê"** explícito para cada escolha do algoritmo (por que elevar ao quadrado? por que k ímpar?).
- Nomeie o fenômeno quando ele aparecer na tela (*underfitting*, *overfitting*, *maldição da dimensionalidade*).
- Antecipe os erros comuns do aluno com `aviso(...)`.

## Dados didáticos

Um bom dataset de aula é **pequeno** (10–40 pontos), **com contexto real** (preço de imóvel,
consumo de combustível, tempo de entrega) e **escolhido para mostrar o fenômeno**. Procedimento:

1. Defina o que precisa aparecer (ex.: "teste mínimo no grau 2; grau 9 zera o treino").
2. Escreva o gerador com semente e alguns parâmetros livres (n, ruído, semente da divisão).
3. Rode uma busca (script descartável) e escolha a combinação que mostra o efeito com mais clareza.
4. Fixe os valores no `algoritmo.py` com um comentário explicando o porquê.

Ofereça dois cenários quando ajudar o contraste (um em que o algoritmo brilha e outro em que falha).

## Ideias de visual por família

| Família | Visual central | Interação |
|---|---|---|
| Regressão | pontos + curva, resíduos, curva treino × teste | parâmetros, grau, regularização λ |
| Classificação | mapa de probabilidade + fronteira (`go.Contour` com `coloring="none"`) + pontos por classe; matriz de confusão (componente local da Regressão Logística: suba-o para o DS na 2ª aula que usar) | limiar, k, profundidade |
| Árvores/ensembles | árvore desenhada + partições retangulares no plano | profundidade, nº de árvores |
| Clusterização | pontos coloridos por cluster, centróides `x` verdes, `ligacoes` ponto→centróide | k, iteração (animação) |
| Redução de dimensionalidade | nuvem original × projetada, variância explicada | nº de componentes |
| Associação | tabela de transações, suporte/confiança em barras | suporte mínimo |
| Reforço | grade do ambiente, tabela Q como heatmap, recompensa por episódio | ε, α, γ, episódio (animação) |
| Deep learning | diagrama da rede, curva de perda, ativações | nº de neurônios/camadas, época |
