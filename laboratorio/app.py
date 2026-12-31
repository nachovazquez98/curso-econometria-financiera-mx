"""
Laboratorio interactivo del Curso de Econometría Financiera MX.

Ejecutar desde la raíz del repositorio:
    streamlit run laboratorio/app.py
"""

import streamlit as st

st.set_page_config(page_title="Laboratorio · Curso de Econometría Financiera MX", page_icon="📊", layout="wide")

from comun import barra_lateral  # noqa: E402

paginas = {
    "": [st.Page("paginas/inicio.py", title="Inicio", icon="🏠", default=True)],
    "Módulo I · Fundamentos": [
        st.Page("paginas/rendimientos.py", title="Rendimientos y volatilidad", icon="📈"),
        st.Page("paginas/regresion_beta.py", title="Regresión y beta", icon="📐"),
        st.Page("paginas/portafolio.py", title="Portafolio de Markowitz", icon="💼"),
    ],
    "Módulo II · Series de tiempo": [
        st.Page("paginas/procesos.py", title="Procesos y estacionariedad", icon="🔁"),
        st.Page("paginas/holt_winters.py", title="Holt-Winters", icon="📅"),
        st.Page("paginas/arima.py", title="ARIMA", icon="📉"),
    ],
    "Módulo III · Aprendizaje automático": [
        st.Page("paginas/knn.py", title="Clasificación con KNN", icon="🎯"),
        st.Page("paginas/pca_clustering.py", title="PCA y clustering", icon="🧩"),
        st.Page("paginas/ridge_lasso.py", title="Ridge y LASSO", icon="⚖️"),
    ],
    "Módulo IV · Econometría avanzada": [
        st.Page("paginas/garch.py", title="GARCH y VaR", icon="🌪️"),
        st.Page("paginas/var_granger.py", title="VAR y Granger", icon="🕸️"),
        st.Page("paginas/cointegracion.py", title="Cointegración", icon="🔗"),
    ],
}

navegacion = st.navigation(paginas)
barra_lateral()
navegacion.run()
