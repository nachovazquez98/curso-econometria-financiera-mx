#!/usr/bin/env bash
# Crea el entorno aislado .venv e instala las dependencias. Solo hace algo la primera vez.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ -x .venv/bin/python ] && .venv/bin/python -c "import streamlit, statsmodels, arch, sklearn" 2>/dev/null; then
    exit 0
fi

# Prueba cada Python disponible (3.10 o más reciente) hasta que uno cree bien el entorno
PY=""
for candidato in python3.12 python3.13 python3.11 python3.10 python3 python; do
    command -v "$candidato" >/dev/null 2>&1 || continue
    "$candidato" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' 2>/dev/null || continue
    rm -rf .venv
    if "$candidato" -m venv .venv >/dev/null 2>&1 && .venv/bin/python -c "import encodings, ensurepip" 2>/dev/null; then
        PY="$candidato"
        break
    fi
done
if [ -z "$PY" ]; then
    rm -rf .venv
    echo "No se encontró un Python 3.10 o más reciente que funcione."
    echo "Instálalo desde https://www.python.org/downloads/ y vuelve a abrir este archivo."
    echo "En Ubuntu o Debian también puede hacer falta: sudo apt install python3-venv"
    exit 1
fi

echo "Instalando por primera vez con $("$PY" --version)."
echo "Necesita internet y tarda unos minutos. Las siguientes veces abrirá de inmediato."
.venv/bin/python -m pip install --upgrade pip --quiet
.venv/bin/python -m pip install -r requirements.txt
echo "Instalación lista."
