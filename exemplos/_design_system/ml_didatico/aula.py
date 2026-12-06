"""Descrição declarativa de uma aula: metadados, etapas e linha do tempo."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import TypedDict

import reflex as rx


class Marco(TypedDict):
    """Um evento da linha do tempo da sidebar de história."""

    ano: str  # "1805", "1896–1897", "Hoje"
    autor: str
    titulo: str
    texto: str  # 2–4 frases
    links: list[tuple[str, str]]  # (rótulo, url) — só URLs verificadas!


@dataclass(frozen=True)
class Etapa:
    nome: str  # rótulo curto da trilha ("Treino × teste")
    icone: str  # nome Lucide (https://lucide.dev/icons)
    titulo: str  # título grande da etapa
    subtitulo: str  # 1 frase: o que o aluno vai entender
    render: Callable[[], rx.Component]  # devolve duas_colunas(...) ou coluna_unica(...)


@dataclass(frozen=True)
class Aula:
    titulo: str  # "Regressão Linear e Polinomial"
    trilha: str  # caminho no mapa: "MACHINE LEARNING · SUPERVISIONADO · REGRESSÃO"
    etapas: list[Etapa]
    historia: list[Marco] = field(default_factory=list)
    historia_titulo: str = "A história do algoritmo"
    historia_subtitulo: str = ""
