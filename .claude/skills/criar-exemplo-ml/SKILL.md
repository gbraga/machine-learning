---
name: criar-exemplo-ml
description: Cria um novo exemplo didático interativo de algoritmo de Machine Learning (app Reflex em etapas navegáveis, com sidebar de história) usando o design system ml_didatico deste repositório. Use quando o usuário pedir para criar, começar ou montar o exemplo/aula/demonstração de um algoritmo do mapa (ex. "cria o exemplo de Regressão Logística", "próximo exemplo: K-Means", "faz a aula do KNN"), ou para adaptar um exemplo existente ao padrão do design system.
---

# Criar um exemplo didático de ML

Cada exemplo é uma **aula interativa**: 8 a 14 etapas navegáveis que levam o aluno do problema
ao resultado, com fórmulas que mostram os números reais, gráficos que respondem aos controles e
uma sidebar com a história do algoritmo. Layout, navegação, cores e componentes vêm do design
system; o exemplo só descreve o conteúdo.

## Onde está cada coisa

| O quê | Caminho (a partir da raiz do repositório) |
|---|---|
| Mapa dos algoritmos (define a pasta do exemplo) | `mapa-machine-learning.md` |
| Índice das pastas de exemplos | `exemplos/README.md` |
| **Design system: leia antes de escrever qualquer tela** | `exemplos/_design_system/README.md` |
| Código do design system | `exemplos/_design_system/ml_didatico/` |
| Template executável (vitrine dos componentes) | `exemplos/_template/` |
| Exemplo de referência completo | `exemplos/01-supervisionado/01-regressao/01-regressao-linear-e-polinomial/` |
| Roteiro pedagógico (como montar as etapas) | [references/roteiro-pedagogico.md](references/roteiro-pedagogico.md) |
| Armadilhas do Reflex já encontradas | [references/armadilhas.md](references/armadilhas.md) |
| Verificação visual automática | [scripts/tour.py](scripts/tour.py) |

## Fluxo

### 1. Situar o algoritmo e planejar a aula

1. Ache o algoritmo em `mapa-machine-learning.md`. A pasta segue os ramos do mapa:
   `exemplos/<NN-ramo>/<NN-família>/<NN-algoritmo>/` (ex.: `01-supervisionado/02-classificacao/01-regressao-logistica`).
   O mapa agrupa alguns algoritmos num só nó (ex.: "K-Means · Hierárquica · DBSCAN"); escolha com
   o usuário se cada um vira uma aula ou se a aula cobre o grupo.
2. Leia `references/roteiro-pedagogico.md` e escreva o **plano da aula**: tabela com as etapas
   (nome curto, ícone Lucide, título, a pergunta que a etapa responde, o visual e o controle),
   os conjuntos de dados (qual fenômeno cada um precisa mostrar) e os marcos da história.
3. Mostre o plano ao usuário antes de implementar. É a decisão mais cara de mudar depois.

### 2. Gerar o esqueleto

```bash
cd exemplos
.venv/bin/python -m ml_didatico.novo <pasta> --app <nome_py> --titulo "<Título>" \
    --trilha "MACHINE LEARNING · <RAMO> · <FAMÍLIA>"
```

Se `exemplos/.venv` não existir: `uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python -r requirements.txt`.
O `--app` é um identificador Python (minúsculas, `_`, sem acento) e precisa ser diferente de `modelo`.

O esqueleto traz 6 arquivos no pacote `<app>/`. Implemente-os **nesta ordem**:

| Arquivo | Conteúdo | Regras |
|---|---|---|
| `algoritmo.py` | Dados e matemática em NumPy puro | Sem scikit-learn: cada número da tela vem de uma linha legível. Dados sintéticos com semente fixa. |
| `state.py` | `class State(EstadoAula, rx.State)` | Vars dos controles e `@rx.var` com tudo que a tela mostra (números já formatados com `br`/`sig`). |
| `graficos.py` | Funções `fig_*` → `go.Figure` | Sempre `estilizar(...)` e as cores de `COR`/`PARAMETROS`/`CATEGORIAS`. |
| `conteudo.py` | Uma função por etapa + `AULA` | Cada função devolve `duas_colunas(esquerda=[…], direita=[…])`. |
| `historia.py` | `LINHA_DO_TEMPO: list[Marco]` | Só links verificados (passo 4). |
| `<app>.py` | `app = criar_app(AULA, State)` | Já pronto; não mexa. |

### 3. Implementar

- **Algoritmo primeiro, e validado.** Compare com uma referência (`np.polyfit`, scikit-learn
  num teste descartável) antes de escrever tela.
- **Ajuste os dados ao fenômeno.** Um dataset didático é *escolhido*: busque sementes e parâmetros
  até que o efeito apareça com clareza (ex.: grau 2 com o menor erro de teste e grau 9 zerando o
  erro de treino). Faça um script de busca e confira os números.
- **Estado:** cálculos pesados vão em funções com `@lru_cache` que recebem os parâmetros como
  **argumentos explícitos** (`historico(self.dataset, self.taxa)`); o Reflex só rastreia
  dependências do que aparece dentro do `@rx.var`.
- **Tela:** só componentes do design system e cores de tokens. Se faltar um componente, crie-o
  localmente no exemplo; ele só sobe para o design system quando dois exemplos precisarem.
- Textos em pt-BR, curtos, com **pelo menos um `ponto_chave` por etapa**.

### 4. História com links verificados

Liste os marcos (quem, quando, o quê, por que importou) e **abra cada URL antes de usar**: use o
agente `web-fetch` com a lista inteira numa única chamada. Descarte o que der 404. DOIs de editoras
que bloqueiam robôs (Taylor & Francis, JSTOR) podem ficar se o DOI for o identificador oficial.
Prioridade das fontes: artigo original (DOI, arXiv, archive.org) → Wikipédia pt → Wikipédia en.
Nunca invente nem "complete" uma URL de memória.

### 5. Validar

```bash
cd exemplos
(cd <pasta> && "$OLDPWD/.venv/bin/reflex" compile)              # pega erros de props/tipos rápido
./rodar.sh <pasta> --frontend-port 3011 --backend-port 8011      # em background
cd ../.claude/skills/criar-exemplo-ml/scripts
uv run -q --with playwright python tour.py --url http://localhost:3011 --saida <scratchpad>/shots
```

Use portas livres e diferentes por exemplo; ao terminar, pare o servidor (`lsof -t -i :3011 -i :8011 | xargs kill`).

O `tour.py` percorre todas as etapas, salva screenshots e aponta erros de JS, conteúdo fora da
tela e navegação quebrada. **Abra os screenshots e olhe cada etapa.** Depois teste as interações
que importam (sliders, seletores, Animar) com um script Playwright curto: clique, espere e leia o
valor exibido. Um `0 / 40` depois de "Animar" indica erro no backend; leia o log do `reflex run`.

### 6. Fechar

- Preencha a tabela "As etapas" no `README.md` do exemplo.
- Marque o exemplo como pronto (✅) em `exemplos/README.md`.
- Pare os servidores que você iniciou.
- Relate ao usuário: o que a aula cobre, como rodar (`./rodar.sh <pasta>`) e o que foi verificado.

## Checklist de qualidade

- [ ] Cada etapa responde a **uma** pergunta e tem um `ponto_chave`
- [ ] As etapas centrais têm algo para mexer, com efeito visível
- [ ] Fórmulas mostram os números reais dos dados, com as cores do `QUADRO` pareadas aos gráficos
- [ ] Treino/teste/modelo/erro usam sempre `COR[...]`; nenhum hexadecimal solto no exemplo
- [ ] Há uma etapa de avaliação em dados de **teste** e uma de previsão/experimento livre
- [ ] O resumo final tem armadilhas e o código equivalente em scikit-learn
- [ ] Todos os links da história foram abertos e funcionam
- [ ] `tour.py` sem problemas e screenshots revisados
