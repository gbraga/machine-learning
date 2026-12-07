# Armadilhas já encontradas (Reflex 0.11 + Plotly)

Cada item aconteceu de verdade ao construir os exemplos. Se algo se comportar de forma estranha,
comece por aqui.

| Sintoma | Causa | Solução |
|---|---|---|
| `TypeError: Invalid var passed for prop Flex.direction` | Lista responsiva em prop tipada | `direction=rx.breakpoints(initial="column", lg="row")`. Listas só funcionam em props de estilo (`width`, `padding`…). |
| `AttributeError: No reflex attribute kbd` | Componente inexistente nesta versão | Monte com `rx.text` estilizado (o layout do DS já tem as teclas ← →). |
| O conteúdo da etapa aparece ~1000 px abaixo, tela em branco | `rx.scroll_area` sem altura ocupa a tela toda | Dê `height` fixa ao scroll horizontal (o DS usa `62px`). |
| O slider "volta" depois de arrastar rápido | `@rx.event(throttle=…)` descarta o último valor | **Nunca** use throttle/debounce em handlers de slider controlado. |
| Animação parada em `0 / N`; log: `'StateProxy' has no attribute` | Em eventos `background=True`, `type(self)` é o proxy | Leia constantes de classe com `self.X`. |
| Um `@rx.var` não atualiza quando o controle muda | Dependência lida dentro de um método auxiliar não é rastreada | Leia `self.algo` dentro do próprio `@rx.var` e passe como argumento para funções com `lru_cache`. |
| Gráfico não se ajusta ao abrir/fechar a sidebar | Plotly só escuta `resize` da janela | O DS já dispara `resize` em `alternar_sidebar`; se mudar o layout por outro evento, use `rx.call_script(RESIZE_JS)`. |
| O gráfico fica vazio por alguns segundos na 1ª visita | O servidor de dev compila o bundle do Plotly sob demanda | É normal em dev; o `tour.py` já espera. Não é bug do app. |
| Mudança no design system não aparece no app rodando | O hot reload só observa a pasta do app | Rode pelo `exemplos/rodar.sh` (define `REFLEX_HOT_RELOAD_INCLUDE_PATHS`) ou reinicie. |
| `x̄` aparece quebrado | Mácron combinante mal suportado na fonte mono | Fórmulas usam `FONTE` (Inter), não `MONO`. |
| Markdown mostra `<span …>` literal | `rx.markdown` não renderiza HTML cru | Use `texto_colorido(...)` ou `rx.text(..., as_="span")`. |
| Bloco de código com tokens embaralhados | `wrap_long_lines=True` no `code_block` | Use `cartao_codigo` (rolagem horizontal). |
| Eixo log achatado por um valor ≈ 1e-25 | Erro de treino ~0 numa interpolação exata | Piso (`max(v, 1e-3)`) + anotação "≈ 0". |
| Polinômio de grau alto explode o eixo y | Curva fora da faixa dos dados | Fixe o eixo com `faixa_com_folga(dados)`. |
| `rx.cond(python_bool, …)` estranho | Condição Python, não Var | Use `if` comum do Python ao montar o componente. |
| Teste Playwright clica no lugar errado | Texto repetido (trilha × sidebar × título) | Use `get_by_role("radio"/"button", name=…)` ou `.last`/`.first`. |
| Script de teste chamado `inspect.py` quebra o `asyncio` | Sombreia o módulo da biblioteca padrão | Nunca nomeie scripts com nomes de módulos padrão. |
| Rótulo "β₀" aparece como "B₀" | `text-transform: uppercase` transforma β em Β (beta maiúsculo) | Use `caixa_alta(texto)` do DS (o `metrica` já usa); nunca `text_transform="uppercase"` em texto com letras gregas. |
| No Playwright, as setas ← → param de trocar de etapa | O foco ficou num slider (o DS ignora as setas ali, de propósito) | `await pg.evaluate("document.activeElement?.blur()")` antes de navegar pelo teclado. |
| Mudança no DS não aparece mesmo com o `rodar.sh` | O `.web` compilado ficou com a versão antiga | Pare o servidor (`lsof -t -i :PORTA \| xargs kill`) e rode de novo; confira o texto no `.web/app/routes/_index.jsx`. |
| `RankWarning` do NumPy poluindo o terminal | Ajuste polinomial mal condicionado (proposital) | `warnings.filterwarnings("ignore", category=np.exceptions.RankWarning)`. |
| Aviso "Event handler … blocked the event loop" no log | Muitas vars calculadas com figuras no carregamento | Aceitável (~0,6 s). Se crescer, cacheie com `lru_cache` por argumentos. |
