"""Cria um exemplo novo a partir de exemplos/_template.

    cd exemplos
    .venv/bin/python -m ml_didatico.novo 01-supervisionado/02-classificacao/01-regressao-logistica \\
        --app logistica \\
        --titulo "Regressão Logística" \\
        --trilha "MACHINE LEARNING · SUPERVISIONADO · CLASSIFICAÇÃO"

O destino é relativo à pasta exemplos/ (ou absoluto). O app_name precisa ser um
identificador Python (minúsculas, sem hífen nem acento).
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

PASTA_EXEMPLOS = Path(__file__).resolve().parents[2]
TEMPLATE = PASTA_EXEMPLOS / "_template"
APP_TEMPLATE = "modelo"
IGNORAR = shutil.ignore_patterns(".web", ".states", "__pycache__", "reflex.lock", "*.pyc", "assets")

README = """# {titulo}: exemplo didático interativo

Aula em etapas navegáveis (Voltar/Avançar, trilha clicável, setas ← →) com sidebar de história.
Construída com o design system [`ml_didatico`]({rel_ds}/README.md).

## Como rodar

Na pasta `exemplos/` (ambiente compartilhado com o design system):

```bash
uv venv --python 3.12 .venv                                   # só na primeira vez
uv pip install --python .venv/bin/python -r requirements.txt  # só na primeira vez
./rodar.sh {destino}                                          # http://localhost:3000
```

## As etapas

| # | Etapa | O que você vê / faz |
|---|---|---|
| 1 | … | … |
"""


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("destino", help="pasta do novo exemplo (relativa a exemplos/)")
    ap.add_argument("--app", required=True, help="app_name do Reflex (identificador Python)")
    ap.add_argument("--titulo", required=True, help='ex.: "Regressão Logística"')
    ap.add_argument("--trilha", required=True, help='ex.: "MACHINE LEARNING · SUPERVISIONADO · CLASSIFICAÇÃO"')
    a = ap.parse_args(argv)

    if not re.fullmatch(r"[a-z_][a-z0-9_]*", a.app) or a.app == APP_TEMPLATE:
        print(f"--app inválido: {a.app!r} (use minúsculas, dígitos e _; diferente de {APP_TEMPLATE!r})")
        return 2
    destino = Path(a.destino)
    if not destino.is_absolute():
        destino = PASTA_EXEMPLOS / destino
    if destino.exists() and any(destino.iterdir()):
        print(f"Destino já existe e não está vazio: {destino}")
        return 2

    shutil.copytree(TEMPLATE, destino, ignore=IGNORAR, dirs_exist_ok=True)
    (destino / APP_TEMPLATE / f"{APP_TEMPLATE}.py").rename(destino / APP_TEMPLATE / f"{a.app}.py")
    (destino / APP_TEMPLATE).rename(destino / a.app)

    rx = destino / "rxconfig.py"
    rx.write_text(rx.read_text().replace(f'configuracao("{APP_TEMPLATE}")', f'configuracao("{a.app}")'))

    conteudo = destino / a.app / "conteudo.py"
    texto = conteudo.read_text()
    texto = texto.replace('titulo="Template · Modelo da Média"', f"titulo={a.titulo!r}")
    texto = texto.replace('trilha="MACHINE LEARNING · TEMPLATE DO DESIGN SYSTEM"', f"trilha={a.trilha!r}")
    conteudo.write_text(texto)

    rel_exemplos = Path(*([".."] * len(destino.relative_to(PASTA_EXEMPLOS).parts))) \
        if destino.is_relative_to(PASTA_EXEMPLOS) else PASTA_EXEMPLOS
    (destino / "README.md").write_text(
        README.format(titulo=a.titulo, rel_ds=rel_exemplos / "_design_system",
                      destino=destino.relative_to(PASTA_EXEMPLOS) if destino.is_relative_to(PASTA_EXEMPLOS)
                      else destino)
    )

    print(f"Exemplo criado em {destino}")
    print(f"  app_name: {a.app}   (pacote {destino / a.app})")
    print("  Próximo: edite algoritmo.py → state.py → graficos.py → conteudo.py → historia.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
