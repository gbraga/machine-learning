"""Design tokens: a única fonte de cores, fontes, raios e sombras do design system.

Regra de ouro: **uma cor = um significado**, em todos os exemplos. Se "teste" é
âmbar na regressão, é âmbar também no KNN, na árvore de decisão e no K-Means.
"""

from __future__ import annotations

# --------------------------------------------------------------------------- #
# Tipografia
# --------------------------------------------------------------------------- #
FONTE = "'Inter', system-ui, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, monospace"  # números, tabelas, código
FONTES_URL = (
    "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800"
    "&family=JetBrains+Mono:wght@500;700&display=swap"
)

# --------------------------------------------------------------------------- #
# Marca (interface)
# --------------------------------------------------------------------------- #
PRIMARIA = "#6d28d9"  # violeta: ação, etapa ativa, destaques da UI
SECUNDARIA = "#2563eb"  # azul: segunda cor dos gradientes
PRIMARIA_ESCURA = "#2e1065"
PRIMARIA_CLARA = "#ede9fe"
PRIMARIA_FUNDO = "#f5f3ff"
ACENTO_RADIX = "violet"  # accent_color do tema Radix

GRADIENTE_CABECALHO = f"linear-gradient(120deg, {PRIMARIA_ESCURA} 0%, {PRIMARIA} 55%, {SECUNDARIA} 100%)"
GRADIENTE_BOTAO = f"linear-gradient(120deg, {PRIMARIA}, {SECUNDARIA})"
GRADIENTE_ICONE = f"linear-gradient(135deg, {PRIMARIA}, {SECUNDARIA})"
GRADIENTE_PAGINA = "linear-gradient(180deg, #faf5ff 0%, #f8fafc 40%, #ffffff 100%)"

# Texto e superfícies
TITULO = "#1e1b4b"
TEXTO = "#0f172a"
TEXTO_SECUNDARIO = "#475569"
TEXTO_SUAVE = "#64748b"
TEXTO_APAGADO = "#94a3b8"
BORDA = "#ede9fe"
BORDA_NEUTRA = "#e2e8f0"
SUPERFICIE = "white"
SUPERFICIE_NEUTRA = "#f8fafc"

# Sidebar de história ("noite")
SIDEBAR_FUNDO = "linear-gradient(180deg, #1e1b4b 0%, #0f172a 100%)"
SIDEBAR_BORDA = "#312e81"
SIDEBAR_TITULO = "white"
SIDEBAR_TEXTO = "#c7d2fe"
SIDEBAR_SUAVE = "#a5b4fc"
SIDEBAR_MARCO = "#a78bfa"
SIDEBAR_LINK = "#fbbf24"
SIDEBAR_LINK_HOVER = "#fde68a"

# Raios e sombras
RAIO_CARD = "18px"
RAIO_MEDIO = "14px"
RAIO_PILULA = "999px"
SOMBRA_CARD = "0 12px 32px -16px rgba(76,29,149,.28)"
SOMBRA_DESTAQUE = "0 10px 24px -10px rgba(109,40,217,.8)"
SOMBRA_CABECALHO = "0 8px 30px -12px rgba(46,16,101,.6)"

# --------------------------------------------------------------------------- #
# Cores semânticas de DADOS (gráficos, tabelas, métricas)
# --------------------------------------------------------------------------- #
COR = {
    "treino": "#2563eb",  # azul: dados com resposta conhecida
    "teste": "#f59e0b",  # âmbar: dados guardados para avaliar
    "modelo": "#7c3aed",  # violeta: o que o modelo prevê / fronteira / curva
    "erro": "#ef4444",  # vermelho: erro, resíduo, perda, alerta
    "destaque": "#10b981",  # verde: ponto especial (média, centróide, ótimo, acerto)
    "neutro": "#64748b",  # cinza: dados ainda sem papel definido
}

# Parâmetros do modelo (β₀, β₁, β₂, β₃ / w, b / θ…), na ordem
PARAMETROS = ["#0891b2", "#db2777", "#d97706", "#16a34a"]
PARAMETROS_RADIX = ["cyan", "pink", "amber", "green"]  # mesmo tom, para sliders/badges

# Categorias (classes, clusters, ações…). Use na ordem; no máximo 8.
CATEGORIAS = ["#2563eb", "#f59e0b", "#10b981", "#ef4444", "#8b5cf6", "#06b6d4", "#ec4899", "#84cc16"]

# Escalas contínuas para heatmaps/superfícies (nomes do Plotly)
ESCALA_SEQUENCIAL = "Purples"
ESCALA_DIVERGENTE = "RdBu"

# --------------------------------------------------------------------------- #
# Quadro-negro (fórmulas): as mesmas cores, em tons claros para fundo escuro
# --------------------------------------------------------------------------- #
QUADRO = {
    "texto": "#e2e8f0",  # y, variáveis comuns
    "previsao": "#c4b5fd",  # ŷ, saída do modelo (par de "modelo")
    "entrada": "#93c5fd",  # x, features (par de "treino")
    "erro": "#fca5a5",  # erro, perda, gradiente (par de "erro")
    "soma": "#fde68a",  # Σ, agregados, hiperparâmetros (α, k, λ)
    "destaque": "#6ee7b7",  # médias, centróides (par de "destaque")
    "operador": "#94a3b8",
    "p0": "#22d3ee",  # par de PARAMETROS[0]
    "p1": "#f472b6",  # par de PARAMETROS[1]
    "p2": "#fbbf24",  # par de PARAMETROS[2]
    "p3": "#86efac",  # par de PARAMETROS[3]
    "legenda": "#a5b4fc",
}
QUADRO_FUNDO = "radial-gradient(circle at 30% 0%, #1e1b4b 0%, #0f172a 70%)"
QUADRO_BORDA = "#312e81"

# Cores de destaque das tabelas "zebradas" por coluna
TABELA_DESTAQUE_CABECALHO = "22"  # sufixo alfa hex aplicado à cor da coluna
TABELA_DESTAQUE_CELULA = "0d"
