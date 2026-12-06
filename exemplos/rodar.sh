#!/usr/bin/env bash
# Roda um exemplo com hot reload do exemplo E do design system.
#
#   ./rodar.sh 01-supervisionado/01-regressao/01-regressao-linear-e-polinomial
#   ./rodar.sh _template --frontend-port 3001 --backend-port 8001
set -euo pipefail

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [[ $# -lt 1 ]]; then
  echo "Uso: $0 <pasta-do-exemplo> [opções do 'reflex run']" >&2
  exit 2
fi
ALVO="$1"; shift

if [[ ! -x "$RAIZ/.venv/bin/reflex" ]]; then
  echo "Ambiente não encontrado. Na pasta exemplos/, rode:" >&2
  echo "  uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python -r requirements.txt" >&2
  exit 1
fi

if [[ -d "$RAIZ/$ALVO" ]]; then cd "$RAIZ/$ALVO"; else cd "$ALVO"; fi
export REFLEX_HOT_RELOAD_INCLUDE_PATHS="$RAIZ/_design_system/ml_didatico"
exec "$RAIZ/.venv/bin/reflex" run "$@"
