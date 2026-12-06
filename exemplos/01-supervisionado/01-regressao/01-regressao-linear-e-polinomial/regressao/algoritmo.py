"""Núcleo matemático do exemplo: só NumPy, sem nada de interface.

Tudo aqui é implementado "na mão" (sem scikit-learn) para que cada etapa
mostrada na tela corresponda a uma linha de código legível.
"""

from __future__ import annotations

from dataclasses import dataclass

import warnings

import numpy as np

# Graus altos com poucos pontos são mal condicionados — é exatamente o que
# queremos mostrar (overfitting), então o aviso do NumPy só polui o terminal.
warnings.filterwarnings("ignore", category=np.exceptions.RankWarning)


# --------------------------------------------------------------------------- #
# Conjuntos de dados (sintéticos e reprodutíveis)
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class Dataset:
    chave: str
    nome: str
    descricao: str
    x_nome: str
    y_nome: str
    x_unidade: str
    y_unidade: str
    x: np.ndarray
    y: np.ndarray
    treino: np.ndarray  # índices do conjunto de treino
    teste: np.ndarray  # índices do conjunto de teste

    @property
    def x_treino(self) -> np.ndarray:
        return self.x[self.treino]

    @property
    def y_treino(self) -> np.ndarray:
        return self.y[self.treino]

    @property
    def x_teste(self) -> np.ndarray:
        return self.x[self.teste]

    @property
    def y_teste(self) -> np.ndarray:
        return self.y[self.teste]


def _dividir(n: int, frac_teste: float, semente: int) -> tuple[np.ndarray, np.ndarray]:
    """Embaralha os índices e separa treino/teste (como o train_test_split)."""
    rng = np.random.default_rng(semente)
    idx = rng.permutation(n)
    n_teste = round(n * frac_teste)
    return np.sort(idx[n_teste:]), np.sort(idx[:n_teste])


def _imoveis() -> Dataset:
    """Relação praticamente linear: preço cresce com a área."""
    rng = np.random.default_rng(7)
    n = 20
    area = np.round(rng.uniform(35, 180, n), 0)
    preco = np.round(80 + 4.1 * area + rng.normal(0, 45, n), 0)
    treino, teste = _dividir(n, 0.25, semente=3)
    return Dataset(
        chave="imoveis",
        nome="Preço de imóveis",
        descricao="Queremos prever o preço de um apartamento a partir da sua área.",
        x_nome="Área",
        y_nome="Preço",
        x_unidade="m²",
        y_unidade="R$ mil",
        x=area,
        y=preco,
        treino=treino,
        teste=teste,
    )


def _combustivel() -> Dataset:
    """Relação em "U": gasta-se mais devagar demais e rápido demais."""
    rng = np.random.default_rng(9)
    n = 14  # poucos pontos de propósito: deixa o overfitting bem visível
    vel = np.round(np.linspace(20, 140, n) + rng.normal(0, 2.5, n), 0)
    consumo = np.round(0.0011 * (vel - 78) ** 2 + 5.6 + rng.normal(0, 0.5, n), 2)
    treino, teste = _dividir(n, 0.25, semente=10)
    return Dataset(
        chave="combustivel",
        nome="Consumo × velocidade",
        descricao="Queremos prever o consumo de combustível de um carro a partir da velocidade.",
        x_nome="Velocidade",
        y_nome="Consumo",
        x_unidade="km/h",
        y_unidade="L/100 km",
        x=vel,
        y=consumo,
        treino=treino,
        teste=teste,
    )


DATASETS: dict[str, Dataset] = {d.chave: d for d in (_imoveis(), _combustivel())}


# --------------------------------------------------------------------------- #
# Regressão linear simples
# --------------------------------------------------------------------------- #
def prever_linear(b0: float, b1: float, x: np.ndarray | float) -> np.ndarray | float:
    """ŷ = β₀ + β₁·x"""
    return b0 + b1 * x


def mse(y: np.ndarray, y_hat: np.ndarray) -> float:
    """Erro quadrático médio: média de (y − ŷ)²."""
    return float(np.mean((y - y_hat) ** 2))


def metricas(y: np.ndarray, y_hat: np.ndarray) -> dict[str, float]:
    erro = y - y_hat
    sse = float(np.sum(erro**2))
    sst = float(np.sum((y - y.mean()) ** 2))
    m = float(np.mean(erro**2))
    return {
        "mse": m,
        "rmse": float(np.sqrt(m)),
        "mae": float(np.mean(np.abs(erro))),
        "r2": 1 - sse / sst if sst > 0 else 0.0,
    }


def minimos_quadrados(x: np.ndarray, y: np.ndarray) -> dict[str, float]:
    """Solução fechada de Legendre/Gauss, passo a passo.

    β₁ = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)²
    β₀ = ȳ − β₁·x̄
    """
    x_med = float(x.mean())
    y_med = float(y.mean())
    sxy = float(np.sum((x - x_med) * (y - y_med)))
    sxx = float(np.sum((x - x_med) ** 2))
    b1 = sxy / sxx
    b0 = y_med - b1 * x_med
    return {"x_med": x_med, "y_med": y_med, "sxy": sxy, "sxx": sxx, "b1": b1, "b0": b0}


def gradiente_descendente(
    x: np.ndarray, y: np.ndarray, taxa: float, n_iter: int
) -> list[dict[str, float]]:
    """Gradiente descendente sobre o MSE.

    Para que uma única taxa de aprendizado funcione nos dois conjuntos de dados,
    x é padronizado (z = (x − μ)/σ). Os parâmetros são convertidos de volta
    para a escala original a cada passo, para exibição.
    """
    mu, sigma = float(x.mean()), float(x.std())
    z = (x - mu) / sigma
    w0, w1 = 0.0, 0.0  # começa do zero: "não sei nada"
    hist: list[dict[str, float]] = []
    n = len(x)
    for i in range(n_iter + 1):
        y_hat = w0 + w1 * z
        erro = y_hat - y
        custo = float(np.mean(erro**2))
        g0 = float(2 / n * np.sum(erro))
        g1 = float(2 / n * np.sum(erro * z))
        hist.append(
            {
                "iter": i,
                "b0": w0 - w1 * mu / sigma,
                "b1": w1 / sigma,
                "custo": custo,
                "g0": g0,
                "g1": g1,
            }
        )
        w0 -= taxa * g0
        w1 -= taxa * g1
    return hist


# --------------------------------------------------------------------------- #
# Regressão polinomial
# --------------------------------------------------------------------------- #
def ajustar_polinomio(x: np.ndarray, y: np.ndarray, grau: int) -> np.polynomial.Polynomial:
    """Mínimos quadrados sobre as features [1, x, x², …, xᵈ].

    `Polynomial.fit` reescala x para [-1, 1] internamente, o que evita o mau
    condicionamento da matriz de Vandermonde em graus altos.
    """
    return np.polynomial.Polynomial.fit(x, y, grau)


def coeficientes(p: np.polynomial.Polynomial) -> list[float]:
    """Coeficientes na base original: β₀, β₁, …, βd."""
    return [float(c) for c in p.convert().coef]


def curva_de_erros(ds: Dataset, grau_max: int) -> list[dict[str, float]]:
    """MSE de treino e de teste para cada grau de 1 a grau_max."""
    linhas = []
    for g in range(1, grau_max + 1):
        p = ajustar_polinomio(ds.x_treino, ds.y_treino, g)
        linhas.append(
            {
                "grau": g,
                "treino": mse(ds.y_treino, p(ds.x_treino)),
                "teste": mse(ds.y_teste, p(ds.x_teste)),
            }
        )
    return linhas
