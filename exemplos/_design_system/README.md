# `ml_didatico`: design system dos exemplos de Machine Learning

Pacote Python (Reflex + Plotly) que dá a **todos os exemplos** o mesmo layout, a mesma navegação
e a mesma linguagem visual. Um exemplo novo só descreve **o conteúdo da aula**: algoritmo,
gráficos, etapas e história. O resto vem daqui.

- **Template executável:** [`../_template`](../_template), que também serve de vitrine dos componentes.
- **Exemplo completo:** [Regressão Linear e Polinomial](../01-supervisionado/01-regressao/01-regressao-linear-e-polinomial).
- **Criar um exemplo:** `python -m ml_didatico.novo …` (veja [Começar um exemplo](#começar-um-exemplo)).

---

## 1. Princípios

| # | Princípio | Na prática |
|---|---|---|
| 1 | **Uma ideia por etapa** | Cada etapa responde a uma pergunta. Se precisa de duas, são duas etapas. |
| 2 | **Explicação à esquerda, evidência à direita** | Esquerda (42%): fórmula, texto curto, controles, ponto-chave. Direita (58%): gráfico/tabela que *prova* o que o texto diz. |
| 3 | **Uma cor = um significado** | Treino é sempre azul, teste âmbar, modelo violeta, erro vermelho. Em todos os exemplos. |
| 4 | **Mexer para entender** | Toda etapa central tem algo para o aluno manipular (slider, seletor, animação) com efeito visível. |
| 5 | **Números reais na tela** | Fórmulas aparecem com os valores calculados dos dados, não só com símbolos. |
| 6 | **O ponto-chave é explícito** | Pelo menos um `ponto_chave` por etapa: a frase que o aluno deve lembrar. |
| 7 | **História com fontes** | A sidebar conta quem criou o quê e quando, sempre com link verificado. |
| 8 | **Português do Brasil** | Textos em pt-BR; números com vírgula decimal (`br()`, `sig()`). |

---

## 2. Anatomia da página

```
┌──────────────┬──────────────────────────────────────────────────┐
│              │ CABEÇALHO  trilha do mapa · título · progresso   │  ← Aula.trilha / Aula.titulo
│  HISTÓRIA    ├──────────────────────────────────────────────────┤
│  (toggle)    │ (1) (2) (3) …  trilha de etapas clicável         │  ← Etapa.nome / Etapa.icone
│              ├──────────────────────────────────────────────────┤
│  Aula.       │ ÍCONE  ETAPA n DE N · Etapa.titulo               │
│  historia    │ Etapa.subtitulo                                  │
│  (Marco[])   │ ┌─ esquerda (42%) ───┐ ┌─ direita (58%) ────────┐│  ← Etapa.render()
│              │ │                    │ │                        ││     = duas_colunas(...)
│              ├──────────────────────────────────────────────────┤
│              │ ◀ Voltar      nome da etapa  ← →     Avançar ▶   │
└──────────────┴──────────────────────────────────────────────────┘
```

Tudo isso é gerado por `criar_app(AULA, State)`. Abaixo de 1024 px as colunas empilham.
A navegação funciona por botões, pela trilha e pelas setas ← → do teclado (que não interferem
em sliders).

---

## 3. Tokens (`ml_didatico.tokens`)

### Cores semânticas de dados: `COR`

| Chave | Cor | Significado | Exemplos de uso |
|---|---|---|---|
| `COR["treino"]` | 🔵 `#2563eb` | dado com resposta conhecida | pontos de treino, feature x |
| `COR["teste"]` | 🟠 `#f59e0b` | dado guardado para avaliar | pontos de teste (◇), métricas de teste |
| `COR["modelo"]` | 🟣 `#7c3aed` | o que o modelo produz | reta/curva, fronteira de decisão, ŷ |
| `COR["erro"]` | 🔴 `#ef4444` | erro, perda, alerta | resíduos, custo, previsão ★ |
| `COR["destaque"]` | 🟢 `#10b981` | ponto especial / acerto | média, centróide, ótimo, alvo y |
| `COR["neutro"]` | ⚪ `#64748b` | dado ainda sem papel | nuvem de pontos inicial |

- `PARAMETROS` (+ `PARAMETROS_RADIX`): ciano, rosa, âmbar e verde, para β₀, β₁, β₂, β₃ (ou w, b, θ…), na ordem.
- `CATEGORIAS`: 8 cores para classes, clusters e ações. Use na ordem.
- **Em classificação, a cor é a classe e a forma é o papel:** `CATEGORIAS[0]` = classe 0,
  `CATEGORIAS[1]` = classe 1; ● treino, ◇ vazado = teste; anel `COR["erro"]` = erro de classificação;
  fronteira de decisão em `COR["modelo"]`. Referência: `graficos.py` da
  [Regressão Logística](../01-supervisionado/02-classificacao/01-regressao-logistica) (`fig_mapa`).
- `ESCALA_SEQUENCIAL` / `ESCALA_DIVERGENTE`: escalas Plotly para heatmaps e superfícies.

### Quadro-negro (fórmulas): `QUADRO`

São as mesmas cores, em tons claros para fundo escuro. **Use o par certo:** o símbolo na fórmula
tem a mesma cor do elemento no gráfico.

| Chave | Para | Par de |
|---|---|---|
| `texto` | y, variáveis comuns | — |
| `previsao` | ŷ, saída | `COR["modelo"]` |
| `entrada` | x, features | `COR["treino"]` |
| `erro` | erro, perda, ∂J/∂θ | `COR["erro"]` |
| `soma` | Σ, agregados, hiperparâmetros (α, k, λ) | — |
| `destaque` | médias, centróides | `COR["destaque"]` |
| `p0`…`p3` | parâmetros | `PARAMETROS[0..3]` |

### Interface

`PRIMARIA` (violeta `#6d28d9`) para ação e destaque de UI, `SECUNDARIA` (azul) para gradientes.
Gradientes: `GRADIENTE_CABECALHO`, `GRADIENTE_BOTAO`, `GRADIENTE_ICONE`, `GRADIENTE_PAGINA`.
Texto: `TITULO`, `TEXTO`, `TEXTO_SECUNDARIO`, `TEXTO_SUAVE`, `TEXTO_APAGADO`. Sidebar: `SIDEBAR_*`.
Tipografia: `FONTE` (Inter) para texto e fórmulas, `MONO` (JetBrains Mono) para números, tabelas e código.

---

## 4. Componentes (`from ml_didatico import …`)

Todos aceitam Vars do Reflex nos valores dinâmicos.

### Estrutura

| Componente | Uso |
|---|---|
| `duas_colunas(esquerda=[…], direita=[…])` | Corpo padrão de uma etapa. |
| `coluna_unica(*filhos)` | Etapa com um visual largo. |
| `card(*filhos, **estilo)` | Superfície branca padrão. |
| `card_grafico(fig, altura="420px", titulo=None)` | Card com gráfico Plotly. |
| `grade(*filhos, colunas=2)` | Grade de métricas ou cards pequenos. |
| `titulo_secao(texto, icone)` | Título interno de um card. |

### Texto e destaque pedagógico

| Componente | Uso |
|---|---|
| `md(texto)` | Markdown (negrito, listas). **Sem HTML cru.** |
| `texto_colorido(*partes)` | Parágrafo com trechos coloridos: `("β₀", PARAMETROS[0])`. |
| `ponto_chave(*filhos, titulo="Ponto-chave", icone="lightbulb")` | A frase que o aluno deve lembrar. Variações de título: "Experimente", "Analogia", "A sacada", "Como perceber". |
| `aviso(texto, cor="orange")` | Callout: `red` perigo, `orange` cuidado, `amber` contexto, `blue` informação. |
| `banner_cenario(texto, icone)` | Anuncia troca de dataset ou cenário. |
| `formula(*partes, tamanho="7", legenda=None)` | Quadro-negro: partes = texto ou `(texto, QUADRO[...])`; `"\n"` quebra a linha. |
| `passo_calculo(n, titulo, *conteudo)` | Derivação numerada (use vários num `card`). |

### Números e rótulos

| Componente | Uso |
|---|---|
| `metrica(rotulo, valor, cor, ajuda=None, sufixo=None)` | Número grande com borda na cor semântica. O rótulo vira caixa alta com `caixa_alta()`, que preserva letras gregas (β₀ continua β₀). |
| `destaque_resultado(rotulo, valor, unidade, cor)` | Resultado central grande (previsão). |
| `diagnostico(rotulo, texto, cor_radix)` | Selo + explicação (Underfitting / Bom ajuste / Overfitting). |
| `chip(texto, cor_radix, icone)` | Etiqueta. |
| `legenda_cor(cor, texto, forma)` / `legendas((cor, texto), …)` | Legenda manual fora do gráfico. |

### Dados

| Componente | Uso |
|---|---|
| `grafico(fig, altura)` | Plotly responsivo (sem logo nem laço de seleção). |
| `tabela([(título, chave, cor\|None), …], linhas_var, altura)` | Cabeçalho fixo e rolagem; colunas coloridas pela semântica. `linhas_var` é `list[dict[str, str]]`, já formatada com `br()`. |
| `fluxo((titulo, valor, icone, cor), …)` | Diagrama entrada → modelo → saída. |

### Controles

| Componente | Uso |
|---|---|
| `slider_param(simbolo, rotulo, valor, valor_txt, evento, min, max, passo, indice_cor)` | Parâmetro do modelo, na cor do parâmetro. |
| `slider_rotulado(rotulo, valor, evento, min, max, passo, valor_txt, extremos)` | Hiperparâmetro (grau, k, profundidade). |
| `seletor([(rótulo, valor), …], valor_var, evento, rotulo)` | Controle segmentado (dataset, taxa…). |
| `player_iteracoes(State)` | ⏮ +1 +10 ▶ Animar + slider, para algoritmos iterativos. |

### Fechamento

| Componente | Uso |
|---|---|
| `cartao_resumo(icone, cor, titulo, texto_md)` | Cards do resumo final. |
| `cartao_codigo(codigo, titulo="O mesmo, em scikit-learn")` | Código equivalente (rolagem horizontal). |

---

## 5. Estado: `EstadoAula`

*Mixin* do Reflex com navegação, sidebar e animação. O `State` do exemplo herda dele:

```python
from typing import ClassVar
import reflex as rx
from ml_didatico import EstadoAula

class State(EstadoAula, rx.State):
    ITER_MAX: ClassVar[int] = 40          # só se usar player_iteracoes
    VELOCIDADE_ANIMACAO: ClassVar[float] = 0.18

    taxa: str = "0.1"                     # vars do algoritmo…

    @rx.var
    def fig_custo(self) -> go.Figure:     # …e valores calculados
        return graficos.fig_custo(historico(self.taxa), self.iteracao)
```

| Fornece | Tipo |
|---|---|
| `passo`, `sidebar_aberta`, `iteracao`, `animando` | vars |
| `progresso`, `eh_primeiro`, `eh_ultimo` | vars calculadas |
| `ir_para(i)`, `proxima`, `anterior`, `alternar_sidebar` | eventos de navegação |
| `set_iteracao`, `ir_iter_zero`, `avancar_iter(n)`, `animar` (background) | eventos de iteração |

`TOTAL_ETAPAS` é preenchido por `criar_app`. Leia constantes de classe como `self.X`, nunca
`type(self).X` (em eventos background, `self` é um proxy).

---

## 6. Descrevendo a aula: `Aula`, `Etapa`, `Marco`

```python
from ml_didatico import Aula, Etapa, criar_app

AULA = Aula(
    titulo="Regressão Logística",
    trilha="MACHINE LEARNING · SUPERVISIONADO · CLASSIFICAÇÃO",
    historia=LINHA_DO_TEMPO,                       # list[Marco]
    historia_subtitulo="De Verhulst (1838) às redes neurais.",
    etapas=[
        Etapa("O problema", "rocket", "O que é classificar?", "Uma frase de subtítulo.", e_problema),
        …
    ],
)
app = criar_app(AULA, State)                       # no módulo <app>/<app>.py
```

`Marco` é `{"ano", "autor", "titulo", "texto", "links": [(rótulo, url), …]}`.
Ícones: nomes do [Lucide](https://lucide.dev/icons) (ex.: `rocket`, `database`, `split`, `ruler`,
`calculator`, `mountain`, `trophy`, `sigma`, `wand-sparkles`, `graduation-cap`).

---

## 7. Gráficos (`ml_didatico.graficos`)

| Helper | Faz |
|---|---|
| `estilizar(fig, altura, x_titulo, y_titulo, legenda)` | Visual padrão. **Todo gráfico passa por aqui.** |
| `pontos(x, y, nome, cor, simbolo, vazio, tamanho, texto)` | Dispersão; `vazio=True` indica dado "escondido". |
| `linha(x, y, nome, cor, largura, tracejada)` | Curva do modelo. |
| `segmentos(x, y0, y1)` | Resíduos verticais num único trace. |
| `ligacoes(x0, y0, x1, y1)` | Segmentos livres (ponto → centróide, vizinho). |
| `marcador(x, y, nome, cor, simbolo, rotulo)` | Ponto especial grande. |
| `faixa_com_folga(valores, folga)` | Faixa fixa de eixo (evita que outliers achatem o gráfico). |

Convenções: teste usa `simbolo="diamond"`; previsão usa `★` (`star`) em `COR["erro"]`; médias e
centróides usam `x` em `COR["destaque"]`. Em escala log, use um piso para valores ≈ 0.

## 8. Formatação (`ml_didatico.formatacao`)

`br(1234.5) → "1.234,50"` · `sig(0.001059) → "0,001059"` · `pct(0.873) → "87,3%"` ·
`sobrescrito(2) → "²"` · `subscrito(0) → "₀"`.

---

## Começar um exemplo

```bash
cd exemplos
.venv/bin/python -m ml_didatico.novo 01-supervisionado/02-classificacao/01-regressao-logistica \
    --app logistica --titulo "Regressão Logística" \
    --trilha "MACHINE LEARNING · SUPERVISIONADO · CLASSIFICAÇÃO"
./rodar.sh 01-supervisionado/02-classificacao/01-regressao-logistica
```

O gerador copia o template, renomeia o pacote e preenche título e trilha. `rodar.sh` inicia o
Reflex com hot reload do exemplo **e** do design system.

## Evoluindo o design system

- Mudou algo aqui? Rode o template e a regressão (`./rodar.sh _template`) e confira as telas.
- Componente novo só entra no DS quando **dois** exemplos precisarem dele. Até lá, fica no exemplo.
- Nunca use cor hexadecimal solta num exemplo: adicione um token aqui.
