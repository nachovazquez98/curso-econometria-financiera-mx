#!/usr/bin/env bash
# Abre los notebooks del curso en JupyterLab (macOS y Linux).
set -euo pipefail
cd "$(dirname "$0")"
bash scripts/instalar.sh
echo
echo "Abriendo JupyterLab en tu navegador..."
echo "Para cerrarlo, cierra esta ventana o presiona Ctrl+C."
exec .venv/bin/python -m jupyter lab notebooks "$@"
