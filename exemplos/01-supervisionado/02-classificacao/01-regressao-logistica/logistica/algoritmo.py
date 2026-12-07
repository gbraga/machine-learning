"""Regressão logística em NumPy puro, sem nada de interface.

Tudo é feito "na mão" (sem scikit-learn) para que cada número da tela tenha uma linha legível:

    z = β₀ + β₁x₁ + … + βₖxₖ          (combinação linear, igual à regressão linear)
    p = σ(z) = 1 / (1 + e^(−z))       (sigmoide: transforma z numa probabilidade)
    J = −média[ y·ln p + (1−y)·ln(1−p) ]   (log-loss / entropia cruzada)
    ∂J/∂β = média[ (p − y)·x ]        (mesma forma do gradiente da regressão linear!)

Não existe fórmula fechada: os β vêm do gradiente descendente.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

EPS = 1e-12


# --------------------------------------------------------------------------- #
# Funções básicas
# --------------------------------------------------------------------------- #
def sigmoide(z):
    """σ(z) = 1 / (1 + e^(−z)), com z limitado para não estourar a exponencial."""
    return 1.0 / (1.0 + np.exp(-np.clip(z, -500, 500)))


def logit(p: float) -> float:
    """Inversa da sigmoide: ln(p / (1 − p)), o log das chances."""
    p = min(max(p, EPS), 1 - EPS)
    return float(np.log(p / (1 - p)))


def perda_ponto(y, p):
    """Log-loss de cada exemplo: −ln p se y = 1, −ln(1 − p) se y = 0."""
    p = np.clip(p, EPS, 1 - EPS)
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))


def log_loss(y, p) -> float:
    return float(np.mean(perda_ponto(y, p)))


def prob(X: np.ndarray, beta: np.ndarray) -> np.ndarray:
    """p = σ(β₀ + X·β[1:]). X tem uma coluna por feature."""
    return sigmoide(beta[0] + X @ beta[1:])


def acuracia(y, p, limiar: float = 0.5) -> float:
    return float(np.mean((p >= limiar).astype(int) == y))


def confusao(y, p, limiar: float = 0.5) -> dict[str, int]:
    """Matriz de confusão: vp, fp, fn, vn (positivo = classe 1)."""
    yh = (p >= limiar).astype(int)
    return {
        "vp": int(np.sum((yh == 1) & (y == 1))),
        "fp": int(np.sum((yh == 1) & (y == 0))),
        "fn": int(np.sum((yh == 0) & (y == 1))),
        "vn": int(np.sum((yh == 0) & (y == 0))),
    }


def metricas(c: dict[str, int]) -> dict[str, float]:
    n = sum(c.values())
    prev_pos = c["vp"] + c["fp"]
    real_pos = c["vp"] + c["fn"]
    return {
        "acuracia": (c["vp"] + c["vn"]) / n if n else 0.0,
        "precisao": c["vp"] / prev_pos if prev_pos else 1.0,
        "recall": c["vp"] / real_pos if real_pos else 1.0,
    }


# --------------------------------------------------------------------------- #
# Treino: gradiente descendente (com x padronizado) e Newton (referência)
# --------------------------------------------------------------------------- #
def _padronizar(X: np.ndarray):
    mu, sd = X.mean(axis=0), X.std(axis=0)
    return (X - mu) / sd, mu, sd


def _para_escala_original(b: np.ndarray, mu: np.ndarray, sd: np.ndarray) -> np.ndarray:
    """z = b₀ + Σ bⱼ(xⱼ − μⱼ)/σⱼ  ⇒  βⱼ = bⱼ/σⱼ  e  β₀ = b₀ − Σ bⱼμⱼ/σⱼ."""
    beta = np.empty_like(b)
    beta[1:] = b[1:] / sd
    beta[0] = b[0] - np.sum(b[1:] * mu / sd)
    return beta


def gradiente_descendente(X: np.ndarray, y: np.ndarray, taxa: float, n_iter: int) -> list[dict]:
    """Histórico do treino, com os β já convertidos para a escala original dos dados.

    Padronizar x (média 0, desvio 1) deixa todos os β com a mesma "velocidade";
    sem isso, β₀ levaria milhares de passos para andar.
    """
    Z, mu, sd = _padronizar(X)
    b = np.zeros(X.shape[1] + 1)
    hist = []
    for i in range(n_iter + 1):
        p = prob(Z, b)
        erro = p - y                                   # (p − y): o "resíduo" da logística
        grad = np.concatenate([[erro.mean()], Z.T @ erro / len(y)])
        hist.append({
            "iter": i,
            "beta": _para_escala_original(b, mu, sd),
            "custo": log_loss(y, p),
            "grad": float(np.linalg.norm(grad)),
        })
        b = b - taxa * grad
    return hist


def newton(X: np.ndarray, y: np.ndarray, n_iter: int = 50, ridge: float = 0.0) -> np.ndarray:
    """Máxima verossimilhança exata (IRLS). Usada como referência do ótimo."""
    A = np.column_stack([np.ones(len(X)), X])
    b = np.zeros(A.shape[1])
    for _ in range(n_iter):
        p = sigmoide(A @ b)
        W = p * (1 - p)
        H = A.T @ (A * W[:, None]) + ridge * np.eye(len(b))
        g = A.T @ (p - y) + ridge * b
        b = b - np.linalg.solve(H, g)
    return b


def quadraticas(X: np.ndarray, centro: np.ndarray) -> np.ndarray:
    """[x₁, x₂] → [x₁, x₂, (x₁ − c₁)², (x₂ − c₂)²]: distâncias ao centro, ao quadrado.

    A fronteira continua LINEAR nessas 4 features, mas vira uma elipse no plano original.
    (Centrar antes de elevar ao quadrado evita features enormes e quase colineares, como 50² e 50.)
    """
    return np.column_stack([X, (X - centro) ** 2])


def regressao_linear(x: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    """Mínimos quadrados de y (0/1) em x, para mostrar por que a reta não serve."""
    b1, b0 = np.polyfit(x, y, 1)
    return float(b0), float(b1)


# --------------------------------------------------------------------------- #
# Conjuntos de dados didáticos (sementes escolhidas por busca; veja os comentários)
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class Conjunto:
    nome: str
    features: tuple[str, ...]      # rótulos dos eixos
    simbolos: tuple[str, ...]      # x, x₁, x₂…
    classes: tuple[str, str]       # rótulo da classe 0 e da classe 1
    X_tr: np.ndarray
    y_tr: np.ndarray
    X_te: np.ndarray
    y_te: np.ndarray


def _dividir(X, y, n_teste, semente):
    idx = np.random.default_rng(semente).permutation(len(y))
    te, tr = idx[:n_teste], idx[n_teste:]
    return X[tr], y[tr], X[te], y[te]


def _aprovacao() -> Conjunto:
    """Horas de estudo → aprovado. 24 alunos (18 treino, 6 teste).

    Semente 36 (divisão 11), escolhida por busca: classes equilibradas, sobreposição entre
    ~4 h e ~6 h (ninguém acerta 100%) e um aluno extremo (EXTREMO_H) que faz a reta da
    regressão linear errar 2 alunos a mais. β ótimo ≈ (−5,2; 1,09): cada hora ≈ triplica as chances.
    """
    rng = np.random.default_rng(36)
    h = np.round(rng.uniform(0.5, 9.5, 24) * 2) / 2
    y = (rng.uniform(size=24) < sigmoide(-5.5 + 1.1 * h)).astype(int)
    X_tr, y_tr, X_te, y_te = _dividir(h[:, None], y, 6, 11)
    return Conjunto("Aprovação", ("Horas de estudo",), ("x",), ("Reprovado", "Aprovado"),
                    X_tr, y_tr, X_te, y_te)


def _spam() -> Conjunto:
    """E-mails: palavras suspeitas por 100 palavras e % de letras maiúsculas → spam.

    60 e-mails (40 treino, 20 teste). Semente 22 (divisão 0): a fronteira reta acerta 90% do
    teste, com 1 falso positivo e 1 falso negativo, para a matriz de confusão ter os dois erros.
    """
    rng = np.random.default_rng(22)
    n0, n1 = 32, 28
    ham = rng.normal([2.2, 9.0], [1.3, 4.5], (n0, 2))
    spam = rng.normal([6.0, 21.0], [1.8, 6.5], (n1, 2))
    X = np.round(np.clip(np.vstack([ham, spam]), [0, 0], [12, 45]), 1)
    y = np.r_[np.zeros(n0, int), np.ones(n1, int)]
    X_tr, y_tr, X_te, y_te = _dividir(X, y, 20, 0)
    return Conjunto("Spam", ("Palavras suspeitas (por 100)", "Letras maiúsculas (%)"), ("x₁", "x₂"),
                    ("Normal", "Spam"), X_tr, y_tr, X_te, y_te)


def _qualidade() -> Conjunto:
    """Controle de qualidade: diâmetro (mm) e peso (g) → peça aprovada.

    A peça só é boa perto do valor ideal (50 mm, 120 g): as aprovadas formam um disco
    cercado de reprovadas. Nenhuma reta separa isso; um círculo, sim.
    """
    rng = np.random.default_rng(8)
    n = 70
    d = rng.uniform(44, 56, n)
    w = rng.uniform(108, 132, n)
    r = np.sqrt(((d - 50) / 6) ** 2 + ((w - 120) / 12) ** 2)
    y = (r + rng.normal(0, 0.08, n) < 0.62).astype(int)
    X = np.round(np.column_stack([d, w]), 1)
    X_tr, y_tr, X_te, y_te = _dividir(X, y, 20, 2)
    return Conjunto("Qualidade", ("Diâmetro (mm)", "Peso (g)"), ("x₁", "x₂"),
                    ("Reprovada", "Aprovada"), X_tr, y_tr, X_te, y_te)


APROVACAO = _aprovacao()
SPAM = _spam()
QUALIDADE = _qualidade()

# Aluno "extremo" da etapa 4: estudou muito e, claro, passou. Ele não muda nada para a
# logística, mas entorta a reta da regressão linear e desloca o ponto onde ela cruza 0,5.
EXTREMO_H = 24.0

# Centro das features quadráticas da etapa 12 (média do treino)
CENTRO_QUALIDADE = QUALIDADE.X_tr.mean(axis=0)
