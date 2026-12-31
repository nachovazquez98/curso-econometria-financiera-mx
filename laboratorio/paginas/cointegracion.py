import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
import streamlit as st
from statsmodels.tsa.stattools import adfuller, coint

from comun import encabezado, mostrar, precios, preguntas, selector_fechas, selector_ticker, teoria

warnings.filterwarnings("ignore")

encabezado("🔗 Regresión espuria y cointegración",
           "Simula relaciones espurias, construye series cointegradas y prueba la cointegración con datos reales.",
           notebook="16_cointegracion_y_vecm.ipynb")

teoria(r"""
Dos series $I(1)$ están **cointegradas** si $z_t = y_t - \beta x_t$ es estacionaria: hay un **equilibrio de largo plazo**.

- **Engle-Granger:** MCO en niveles y prueba de raíz unitaria al residuo (valores críticos de MacKinnon). $H_0$: no cointegración.
- **ECM:** $\Delta y_t = c + \gamma\,z_{t-1} + \delta\,\Delta x_t + \varepsilon_t$, con $\gamma < 0$ = velocidad de ajuste.
""")

pestanas = st.tabs(["Regresión espuria", "Simulador de cointegración", "Datos reales"])

with pestanas[0]:
    c1, c2 = st.columns(2)
    n = c1.slider("Observaciones", 50, 2000, 500, 50)
    semilla = c2.number_input("Semilla", 0, 9999, 3)
    rng = np.random.default_rng(int(semilla))
    y, x = np.cumsum(rng.standard_normal(n)), np.cumsum(rng.standard_normal(n))
    m = sm.OLS(y, sm.add_constant(x)).fit()
    md = sm.OLS(np.diff(y), sm.add_constant(np.diff(x))).fit()
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4))
    a1.plot(y, label="y"); a1.plot(x, label="x"); a1.legend(); a1.set_title("Caminatas aleatorias independientes")
    a2.scatter(x, y, s=5, alpha=0.5); a2.set_title(f"Niveles: R² = {m.rsquared:.2f}, t = {m.tvalues[1]:.1f}")
    fig.tight_layout(); mostrar(fig)
    st.write(f"En **niveles** el valor p de la pendiente es {m.pvalues[1]:.2e}; en **diferencias** es "
             f"{md.pvalues[1]:.3f}. Las series son independientes: solo la regresión en diferencias lo refleja.")

with pestanas[1]:
    c1, c2 = st.columns(2)
    phi = c1.slider("Persistencia de la desviación φ (1 = sin cointegración)", 0.0, 1.0, 0.8, 0.01)
    beta = c2.slider("Coeficiente de largo plazo β", 0.1, 2.0, 0.5, 0.1)
    rng = np.random.default_rng(8)
    comun_ = np.cumsum(rng.standard_normal(600))
    dev = np.zeros(600)
    for t in range(1, 600):
        dev[t] = phi * dev[t - 1] + rng.normal()
    a = comun_ + rng.normal(0, 0.5, 600)
    b = beta * comun_ + dev
    _, p_eg, _ = coint(b, a)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4))
    a1.plot(a, label="a"); a1.plot(b, label="b"); a1.legend(); a1.set_title("Series simuladas")
    a2.plot(b - beta * a, color="purple"); a2.set_title("Desviación b − β·a")
    fig.tight_layout(); mostrar(fig)
    st.metric("Engle-Granger valor p", f"{p_eg:.4f}", "cointegradas" if p_eg < 0.05 else "no se detecta cointegración",
              delta_color="off")

with pestanas[2]:
    c1, c2 = st.columns(2)
    with c1:
        ty = selector_ticker("Serie y", "co_y", "NAFTRAC")
    with c2:
        tx = selector_ticker("Serie x", "co_x", "IPC (^MXX)")
    inicio, fin = selector_fechas("coint", pd.Timestamp("2015-01-01"))
    ajustado = st.checkbox("Usar precios ajustados por dividendos", False)
    datos = np.log(precios([ty, tx], inicio, fin, ajustado=ajustado).dropna())
    if datos.shape[1] < 2:
        st.error("Elige dos series distintas con datos.")
        st.stop()
    ly, lx = datos.iloc[:, 0], datos.iloc[:, 1]
    paso1 = sm.OLS(ly, sm.add_constant(lx)).fit()
    z = paso1.resid
    _, p_eg, _ = coint(ly, lx)
    ecm_df = pd.DataFrame({"dy": ly.diff(), "dx": lx.diff(), "z": z.shift(1)}).dropna()
    ecm = sm.OLS(ecm_df["dy"], sm.add_constant(ecm_df[["z", "dx"]])).fit()
    c = st.columns(4)
    c[0].metric("ADF p de y (nivel)", f"{adfuller(ly)[1]:.3f}")
    c[1].metric("β de largo plazo", f"{paso1.params.iloc[1]:.3f}")
    c[2].metric("Engle-Granger valor p", f"{p_eg:.4f}")
    g = ecm.params["z"]
    c[3].metric("Ajuste γ (ECM)", f"{g:.3f}", f"vida media {np.log(0.5) / np.log(1 + g):.1f} días" if -1 < g < 0 else "sin corrección",
                delta_color="off")
    puntaje = (z - z.mean()) / z.std()
    fig, ax = plt.subplots(figsize=(11, 4))
    ax.plot(puntaje, color="purple", linewidth=0.6)
    for nivel in (-2, 2):
        ax.axhline(nivel, color="red", linestyle="--")
    ax.set_title("Desviación del equilibrio estandarizada (z)"); mostrar(fig)

preguntas([
    "En la regresión espuria, cambia la semilla varias veces: ¿qué tan seguido sale un R² 'alto'?",
    "En el simulador, sube φ hacia 1: ¿a partir de qué valor deja de detectarse la cointegración?",
    "Con NAFTRAC vs IPC, activa los precios ajustados: ¿qué pasa con la prueba de Engle-Granger? ¿Por qué?",
    "Prueba un par sin relación económica (por ejemplo WALMEX y Cemex): ¿están cointegrados?",
])
