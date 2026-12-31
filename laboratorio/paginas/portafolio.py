import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from scipy.optimize import minimize

from comun import TICKERS_COMUNES, encabezado, mostrar, precios, preguntas, selector_fechas, teoria

encabezado("💼 Portafolio de Markowitz",
           "Combina activos, observa el efecto de la diversificación y encuentra los portafolios óptimos.",
           notebook="03_portafolio_markowitz.ipynb")

teoria(r"""
$$\mu_p = w'\mu \qquad \sigma_p = \sqrt{w'\Sigma w} \qquad S_p = \frac{\mu_p - r_f}{\sigma_p}$$

El riesgo del portafolio depende de las **covarianzas**: con correlaciones menores a 1, diversificar reduce el riesgo.
""")

acciones = {k: v for k, v in TICKERS_COMUNES.items() if v.endswith(".MX") and v != "NAFTRAC.MX"}
with st.sidebar:
    st.header("Controles")
    elegidos = st.multiselect("Activos", list(acciones), default=["WALMEX", "Grupo México", "América Móvil",
                                                                  "Banorte", "FEMSA", "ASUR"])
    inicio, fin = selector_fechas("port", pd.Timestamp("2022-01-01"))
    rf = st.slider("Tasa libre de riesgo anual (CETES) %", 0.0, 15.0, 10.0, 0.25) / 100
    cortos = st.checkbox("Permitir ventas en corto", False)
    maximo = st.slider("Peso máximo por activo", 0.2, 1.0, 1.0, 0.05)

if len(elegidos) < 2:
    st.warning("Elige al menos dos activos.")
    st.stop()
tickers = [acciones[e] for e in elegidos]
datos = precios(tickers, inicio, fin).dropna()
rend = datos.pct_change().dropna()
mu, sigma = rend.mean().values * 252, rend.cov().values * 252
n = len(tickers)


def stats_port(w):
    r = w @ mu
    s = np.sqrt(w @ sigma @ w)
    return r, s, (r - rf) / s


limites = [(-maximo if cortos else 0, maximo)] * n
suma_uno = ({"type": "eq", "fun": lambda w: w.sum() - 1},)
w0 = np.repeat(1 / n, n)
min_var = minimize(lambda w: stats_port(w)[1], w0, method="SLSQP", bounds=limites, constraints=suma_uno)
max_sharpe = minimize(lambda w: -stats_port(w)[2], w0, method="SLSQP", bounds=limites, constraints=suma_uno)

rng = np.random.default_rng(0)
pesos = rng.dirichlet(np.ones(n), 4000)
sim = np.array([stats_port(w) for w in pesos])

st.subheader("Tu propio portafolio")
columnas = st.columns(n)
manual = np.array([columnas[i].number_input(elegidos[i], 0.0, 1.0, round(1 / n, 2), 0.05, key=f"w{i}")
                   for i in range(n)])
manual = manual / manual.sum() if manual.sum() > 0 else w0
r_m, s_m, sh_m = stats_port(manual)
c = st.columns(3)
c[0].metric("Rendimiento esperado", f"{r_m:.1%}")
c[1].metric("Riesgo", f"{s_m:.1%}", f"{s_m - np.sqrt(np.diag(sigma)) @ manual:+.1%} vs promedio ponderado", delta_color="inverse")
c[2].metric("Sharpe", f"{sh_m:.2f}")

fig, ax = plt.subplots(figsize=(11, 6))
sc = ax.scatter(sim[:, 1], sim[:, 0], c=sim[:, 2], cmap="viridis", s=4)
plt.colorbar(sc, label="Sharpe")
for t, m, s in zip(elegidos, mu, np.sqrt(np.diag(sigma))):
    ax.scatter(s, m, marker="x", color="gray"); ax.annotate(t, (s, m), fontsize=8, xytext=(3, 3), textcoords="offset points")
for nombre, res, color in [("Mínima varianza", min_var, "blue"), ("Máximo Sharpe", max_sharpe, "red")]:
    r_, s_, _ = stats_port(res.x)
    ax.scatter(s_, r_, marker="*", s=300, color=color, edgecolor="white", label=nombre, zorder=3)
ax.scatter(s_m, r_m, marker="D", s=120, color="orange", edgecolor="black", label="Tu portafolio", zorder=3)
ax.set_xlabel("Riesgo anual"); ax.set_ylabel("Rendimiento esperado anual"); ax.legend()
ax.set_title("Portafolios simulados (sin cortos) y óptimos con tus restricciones")
mostrar(fig)

tabla = pd.DataFrame({"Mínima varianza": min_var.x, "Máximo Sharpe": max_sharpe.x, "Tu portafolio": manual},
                     index=elegidos)
st.dataframe(tabla.style.format("{:.1%}"))

preguntas([
    "¿El riesgo de tu portafolio es menor que el promedio ponderado de los riesgos individuales? ¿Por qué?",
    "Sube la tasa libre de riesgo: ¿cómo cambia el portafolio de máximo Sharpe?",
    "Limita el peso máximo a 30%: ¿cuánto Sharpe se pierde?",
    "Permite ventas en corto: ¿qué pasa con los pesos óptimos? ¿Te parecen razonables?",
])
