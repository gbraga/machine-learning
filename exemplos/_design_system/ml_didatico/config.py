"""Configuração padrão do Reflex para um exemplo. Uso no rxconfig.py:

    from ml_didatico.config import configuracao
    config = configuracao("nome_do_app")

Para que mudanças no design system também recarreguem o app em desenvolvimento,
rode pelo script exemplos/rodar.sh: ele define REFLEX_HOT_RELOAD_INCLUDE_PATHS
antes de iniciar o Reflex (definir a variável aqui seria tarde demais).
"""

from __future__ import annotations

import reflex as rx
from reflex.plugins.sitemap import SitemapPlugin


def configuracao(app_name: str, **extra) -> rx.Config:
    from .layout import tema

    return rx.Config(
        app_name=app_name,
        disable_plugins=[SitemapPlugin],
        plugins=[rx.plugins.RadixThemesPlugin(theme=tema())],
        **extra,
    )
