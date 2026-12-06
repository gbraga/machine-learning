"""Ponto de entrada do Reflex (o nome do arquivo = app_name do rxconfig.py)."""

from ml_didatico import criar_app

from .conteudo import AULA
from .state import State

app = criar_app(AULA, State)
