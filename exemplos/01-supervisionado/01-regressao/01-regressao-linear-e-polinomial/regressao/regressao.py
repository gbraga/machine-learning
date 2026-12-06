"""Ponto de entrada do Reflex: o layout inteiro vem do design system."""

from ml_didatico import criar_app

from .conteudo import AULA
from .state import State

app = criar_app(AULA, State)
