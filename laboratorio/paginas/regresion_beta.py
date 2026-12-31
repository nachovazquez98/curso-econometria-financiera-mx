import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
import streamlit as st

from comun import encabezado, mostrar, precios, preguntas, selector_fechas, selector_ticker, teoria

encabezado("📐 Regresión y beta de una acción",
           "Estima por mínimos cuadrados qué tanto se mueve una acción cuando se mueve el mercado.",
           notebook="02_regresion_lineal.ipynb", practica="practica_01_regresion_multiple.md")

teoria(r"""
$$r_{acción,t} = \beta_0 + \beta_1\,r_{mercado,t} + \varepsilon_t \qquad \hat\beta_1 = \frac{\text{Cov}(x,y)}{\text{Var}(x)}$$

- $\beta_1 > 1$: acción **agresiva**. $\beta_1 < 1$: **defensiva**.
- $R^2$: parte del riesgo que es de mercado. $1 - R^2$: riesgo **idiosincrático**, diversificable.
""")

with st.sidebar:
    st.header("Controles")
    accion = selector_ticker("Acción", "beta_accion", "WALMEX")
    mercado = selector_ticker("Mercado", "beta_mercado", "IPC (^MXX)")
    inicio, fin = selector_fechas("beta")
    frecuencia = st.radio("Frecuencia de los rendimientos", ["Diaria", "Semanal", "Mensual"], horizontal=True)
    ventana = st.slider("Ventana para la beta móvil (observaciones)", 20, 260, 120)

intervalo = {"Diaria": "1d", "Semanal": "1wk", "Mensual": "1mo"}[frecuencia]
datos = precios([accion, mercado], inicio, fin, intervalo).dropna()
if datos.shape[1] < 2 or len(datos) < 30:
    st.error("No hay suficientes datos para esa combinación.")
    st.stop()
rend = datos.pct_change().dropna()
y, x = rend.iloc[:, 0], rend.iloc[:, 1]
modelo = sm.OLS(y, sm.add_constant(x)).fit()

c = st.columns(4)
c[0].metric("Beta (β1)", f"{modelo.params.iloc[1]:.2f}")
c[1].metric("R²", f"{modelo.rsquared:.2f}")
c[2].metric("Valor p de β1", f"{modelo.pvalues.iloc[1]:.1e}")
c[3].metric("Riesgo idiosincrático", f"{1 - modelo.rsquared:.0%}")

col1, col2 = st.columns(2)
with col1:
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.scatter(x, y, alpha=0.4, s=10)
    malla = np.linspace(x.min(), x.max(), 50)
    ax.plot(malla, modelo.params.iloc[0] + modelo.params.iloc[1] * malla, color="red")
    ax.set_xlabel(f"Rendimiento {mercado}"); ax.set_ylabel(f"Rendimiento {accion}")
    ax.set_title("Recta de regresión"); mostrar(fig)
with col2:
    beta_movil = (y.rolling(ventana).cov(x) / x.rolling(ventana).var()).dropna()
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.plot(beta_movil, color="purple"); ax.axhline(1, color="gray", linestyle="--")
    ax.set_title(f"Beta móvil ({ventana} observaciones)"); mostrar(fig)

with st.expander("Tabla completa de la regresión"):
    st.text(modelo.summary().as_text())

preguntas([
    "¿Qué emisoras son más defensivas (β < 1)? ¿A qué sector pertenecen?",
    "¿La beta es estable en el tiempo o cambia mucho? ¿Qué pasó con ella en 2020?",
    "Cambia la frecuencia a mensual: ¿cambia la beta? ¿Y el R²?",
    "Prueba la regresión con un activo extranjero como mercado (S&P 500). ¿Qué tan expuesta está la acción a EE. UU.?",
])
