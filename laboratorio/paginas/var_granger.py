import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from statsmodels.tsa.api import VAR

from comun import encabezado, mostrar, precios, preguntas, selector_fechas, selector_ticker, teoria

warnings.filterwarnings("ignore")

encabezado("🕸️ VAR y causalidad de Granger",
           "Modela varios mercados a la vez, prueba quién ayuda a predecir a quién y mira cómo se propagan los choques.",
           notebook="15_var_y_causalidad_granger.ipynb")

teoria(r"""
$$\mathbf{y}_t = \mathbf{c} + A_1\mathbf{y}_{t-1} + \dots + A_p\mathbf{y}_{t-p} + \mathbf{u}_t$$

- $X$ **causa en el sentido de Granger** a $Y$ si el pasado de $X$ mejora el pronóstico de $Y$. Es capacidad **predictiva**, no causalidad económica.
- Las **IRF ortogonalizadas** (Cholesky) dependen del **orden** de las variables.
""")

with st.sidebar:
    st.header("Controles")
    t1 = selector_ticker("Variable 1 (primera en el orden)", "var1", "S&P 500 (^GSPC)")
    t2 = selector_ticker("Variable 2", "var2", "IPC (^MXX)")
    t3 = selector_ticker("Variable 3", "var3", "Peso/dólar (MXN=X)")
    inicio, fin = selector_fechas("var", pd.Timestamp("2015-01-01"))
    frecuencia = st.radio("Frecuencia", ["Diaria", "Semanal"], horizontal=True)
    rezagos = st.slider("Rezagos del VAR (0 = elegir por BIC)", 0, 10, 0)

tickers = list(dict.fromkeys([t1, t2, t3]))
if len(tickers) < 2:
    st.warning("Elige al menos dos variables distintas.")
    st.stop()
datos = precios(tickers, inicio, fin, "1d" if frecuencia == "Diaria" else "1wk").dropna()
rend = np.log(datos).diff().dropna() * 100
modelo = VAR(rend)
p = rezagos or max(1, modelo.select_order(10).selected_orders["bic"])
var = modelo.fit(p)
st.write(f"**VAR({p})** con {var.nobs} observaciones. ¿Estable? {'Sí' if var.is_stable() else 'No'}")

filas = []
for causada in rend.columns:
    for causante in rend.columns:
        if causante != causada:
            prueba = var.test_causality(caused=causada, causing=[causante], kind="f")
            filas.append({"¿causa?": causante, "a": causada, "F": prueba.test_statistic, "valor p": prueba.pvalue,
                          "Rechaza H0 al 5%": "Sí" if prueba.pvalue < 0.05 else "No"})
st.subheader("Causalidad de Granger")
st.dataframe(pd.DataFrame(filas).style.format({"F": "{:.2f}", "valor p": "{:.4f}"}), hide_index=True)

st.subheader("Funciones impulso-respuesta")
c1, c2 = st.columns(2)
impulso = c1.selectbox("Choque en", rend.columns)
respuesta = c2.selectbox("Respuesta de", rend.columns, index=min(1, len(rend.columns) - 1))
irf = var.irf(10)
i, j = list(rend.columns).index(respuesta), list(rend.columns).index(impulso)
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(irf.orth_irfs[:, i, j], marker="o")
inf, sup = irf.errband_mc(orth=True, repl=200, signif=0.05, seed=1)
ax.fill_between(range(11), inf[:, i, j], sup[:, i, j], alpha=0.2)
ax.axhline(0, color="gray")
ax.set_title(f"Respuesta de {respuesta} a un choque de 1σ en {impulso}"); ax.set_xlabel("Periodos")
mostrar(fig)

preguntas([
    "¿Qué mercado 'causa en el sentido de Granger' a los demás? ¿Puede deberse a los horarios de cierre?",
    "Cambia a frecuencia semanal: ¿se mantienen los resultados de Granger?",
    "Cambia el orden de las variables (la primera en la lista va primero en Cholesky). ¿Cambian las IRF?",
    "¿Cuántos periodos tarda en desaparecer la respuesta a un choque? ¿Qué dice eso de la eficiencia del mercado?",
])
