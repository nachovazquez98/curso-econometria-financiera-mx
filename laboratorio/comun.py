"""Piezas compartidas por todas las páginas del laboratorio."""

import contextlib
import io
import os
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

import utilidades  # noqa: E402  (necesita RAIZ en sys.path)

REPO = "https://github.com/nachovazquez98/curso-econometria-financiera-mx"
INICIO_DEFECTO = pd.Timestamp("2019-01-01")
FIN_DEFECTO = pd.Timestamp("2025-01-01")

utilidades.configurar_graficos()


def encabezado(titulo, descripcion, notebook=None, practica=None):
    """Título de la página con ligas al notebook y la práctica relacionados."""
    st.title(titulo)
    st.write(descripcion)
    ligas = []
    if notebook:
        ligas.append(f"📓 [Notebook {notebook[:2]}]({REPO}/blob/main/notebooks/{notebook})")
        ligas.append(f"[Abrir en Colab](https://colab.research.google.com/github/nachovazquez98/"
                     f"curso-econometria-financiera-mx/blob/main/notebooks/{notebook})")
    if practica:
        ligas.append(f"📝 [Práctica]({REPO}/blob/main/practicas/{practica})")
    if ligas:
        st.caption(" · ".join(ligas))


def teoria(texto):
    """Resumen teórico desplegable."""
    with st.expander("📖 Teoría breve", expanded=False):
        st.markdown(texto)


def preguntas(lista):
    """Preguntas guía para experimentar con los controles."""
    with st.expander("🧪 Experimenta: preguntas guía", expanded=False):
        for p in lista:
            st.markdown(f"- {p}")


def barra_lateral():
    """Opciones globales: modo sin conexión."""
    with st.sidebar:
        st.divider()
        sin_red = st.toggle("Modo sin conexión (datos sintéticos)",
                            value=os.environ.get("ECONFIN_SIN_CONEXION", "0") == "1",
                            help="Usa precios simulados en lugar de descargar de Yahoo Finance.")
        os.environ["ECONFIN_SIN_CONEXION"] = "1" if sin_red else "0"
        st.caption("Material basado en las clases de la Prof. Ana Lorena Jiménez Preciado (ESE-IPN).")
    return sin_red


@st.cache_data(show_spinner="Descargando precios…", ttl=6 * 3600)
def _precios_cache(tickers, inicio, fin, intervalo, ajustado, sin_red):
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida):
        datos = utilidades.descargar_yahoo(list(tickers), inicio, fin, intervalo, ajustado)
    return datos, "SINTÉTICOS" in salida.getvalue()


def precios(tickers, inicio, fin, intervalo="1d", ajustado=True):
    """Descarga con caché y avisa en pantalla si se usaron datos sintéticos."""
    tickers = tuple([tickers] if isinstance(tickers, str) else tickers)
    datos, sintetico = _precios_cache(tickers, str(pd.Timestamp(inicio).date()), str(pd.Timestamp(fin).date()),
                                      intervalo, ajustado, os.environ.get("ECONFIN_SIN_CONEXION") == "1")
    if sintetico:
        st.info("Se están usando **precios sintéticos** (sin conexión o Yahoo no respondió). "
                "Todo funciona igual, pero los datos no son reales.", icon="⚠️")
    return datos


def selector_fechas(clave, inicio=INICIO_DEFECTO, fin=FIN_DEFECTO):
    c1, c2 = st.columns(2)
    a = c1.date_input("Desde", inicio, key=f"{clave}_inicio")
    b = c2.date_input("Hasta", fin, key=f"{clave}_fin")
    return pd.Timestamp(a), pd.Timestamp(b)


def mostrar(fig):
    st.pyplot(fig, clear_figure=True)
    plt.close(fig)


TICKERS_COMUNES = {
    "IPC (^MXX)": "^MXX", "S&P 500 (^GSPC)": "^GSPC", "NAFTRAC": "NAFTRAC.MX", "Peso/dólar (MXN=X)": "MXN=X",
    "WALMEX": "WALMEX.MX", "América Móvil": "AMXB.MX", "Grupo México": "GMEXICOB.MX", "Banorte": "GFNORTEO.MX",
    "FEMSA": "FEMSAUBD.MX", "ASUR": "ASURB.MX", "GAP": "GAPB.MX", "OMA": "OMAB.MX", "Cemex": "CEMEXCPO.MX",
    "Bimbo": "BIMBOA.MX",
}


def selector_ticker(etiqueta, clave, defecto="IPC (^MXX)"):
    """Lista de activos frecuentes más la opción de escribir cualquier ticker de Yahoo."""
    opciones = list(TICKERS_COMUNES) + ["Otro…"]
    eleccion = st.selectbox(etiqueta, opciones, index=opciones.index(defecto), key=clave)
    if eleccion == "Otro…":
        return st.text_input("Ticker de Yahoo Finance", "WALMEX.MX", key=f"{clave}_otro").strip().upper()
    return TICKERS_COMUNES[eleccion]
