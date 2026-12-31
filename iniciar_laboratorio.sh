#!/usr/bin/env bash
# Abre el laboratorio interactivo en el navegador (macOS y Linux).
set -euo pipefail
cd "$(dirname "$0")"
bash scripts/instalar.sh
echo
echo "Abriendo el laboratorio en tu navegador..."
echo "Para cerrarlo, cierra esta ventana o presiona Ctrl+C."
exec .venv/bin/python -m streamlit run laboratorio/app.py "$@"
