import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from arch import arch_model
from scipy import stats

from comun import encabezado, mostrar, precios, preguntas, selector_fechas, selector_ticker, teoria

warnings.filterwarnings("ignore")

encabezado("🌪️ Volatilidad condicional y Valor en Riesgo",
           "Estima modelos GARCH, observa el efecto apalancamiento y valida un VaR dinámico fuera de muestra.",
           notebook="14_volatilidad_arch_garch.ipynb")

teoria(r"""
$$r_t = \mu + \varepsilon_t,\quad \varepsilon_t = \sigma_t z_t,\quad \sigma_t^2 = \omega + \alpha\varepsilon_{t-1}^2 + \gamma\varepsilon_{t-1}^2\mathbb{1}(\varepsilon_{t-1}<0) + \beta\sigma_{t-1}^2$$

- **Persistencia:** $\alpha + \beta$ (+ $\gamma/2$ en GJR). **Varianza de largo plazo:** $\omega / (1 - \text{persistencia})$.
- **VaR** a un día: $-(\mu + \sigma_{t+1}\,q_{1-c})$. Se valida contando violaciones (**prueba de Kupiec**).
""")

with st.sidebar:
    st.header("Controles")
    ticker = selector_ticker("Activo", "garch_ticker")
    inicio, fin = selector_fechas("garch", pd.Timestamp("2013-01-01"))
    tipo = st.selectbox("Modelo de volatilidad", ["GARCH", "GJR-GARCH", "EGARCH", "ARCH(1)"])
    dist = st.radio("Distribución de los choques", ["normal", "t"], horizontal=True, index=1)
    confianza = st.select_slider("Nivel de confianza del VaR", [0.90, 0.95, 0.975, 0.99], 0.99)
    corte = st.date_input("Inicio del periodo de backtesting", pd.Timestamp("2022-01-01"))

datos = precios(ticker, inicio, fin)
r = (np.log(datos.iloc[:, 0].dropna()).diff().dropna() * 100).rename("r")
espec = {"GARCH": dict(vol="GARCH", p=1, q=1), "GJR-GARCH": dict(vol="GARCH", p=1, o=1, q=1),
         "EGARCH": dict(vol="EGARCH", p=1, o=1, q=1), "ARCH(1)": dict(vol="ARCH", p=1)}[tipo]
modelo = arch_model(r, mean="Constant", dist=dist, **espec)
ajuste = modelo.fit(disp="off")

p = ajuste.params
c = st.columns(4)
c[0].metric("AIC", f"{ajuste.aic:,.1f}")
if tipo != "EGARCH":
    pers = p.get("alpha[1]", 0) + p.get("beta[1]", 0) + 0.5 * p.get("gamma[1]", 0)
    c[1].metric("Persistencia", f"{pers:.3f}")
    if pers < 1:
        c[2].metric("Volatilidad anual de largo plazo", f"{np.sqrt(p['omega'] / (1 - pers) * 252):.1f}%")
        c[3].metric("Vida media (días)", f"{np.log(0.5) / np.log(pers):.1f}" if pers > 0 else "—")
else:
    c[1].metric("β (persistencia del log σ²)", f"{p['beta[1]']:.3f}")
    c[2].metric("γ (apalancamiento si < 0)", f"{p['gamma[1]']:.3f}")
st.dataframe(pd.DataFrame({"parámetro": p, "valor p": ajuste.pvalues}).T.style.format("{:.4f}"))

fig, ax = plt.subplots(figsize=(11, 4))
ax.plot(r.abs(), color="lightgray", linewidth=0.5, label="|rendimiento|")
ax.plot(ajuste.conditional_volatility, color="crimson", label="Volatilidad condicional")
ax.legend(); ax.set_title("Volatilidad diaria estimada (%)"); mostrar(fig)

st.subheader("Backtesting del VaR")
corte = pd.Timestamp(corte)
if corte <= r.index[300] or corte >= r.index[-50]:
    st.warning("Elige un inicio de backtesting con al menos 300 días antes y 50 después.")
    st.stop()
ajuste_ent = modelo.fit(last_obs=corte, disp="off")
pron = ajuste_ent.forecast(horizon=1, start=corte, reindex=False)
sigma = np.sqrt(pron.variance["h.1"]).shift(1).dropna()
extra = ajuste_ent.params[["nu"]].values if dist == "t" else None
q = modelo.distribution.ppf(1 - confianza, extra)
var = -(ajuste_ent.params["mu"] + sigma * q)
prueba = pd.DataFrame({"r": r, "VaR": var}).dropna()
prueba = prueba[prueba.index >= corte]
violaciones = prueba["r"] < -prueba["VaR"]
x, n, pe = int(violaciones.sum()), len(prueba), 1 - confianza
ph = max(x / n, 1e-10)
lr = -2 * ((n - x) * np.log(1 - pe) + x * np.log(pe)) + 2 * ((n - x) * np.log(1 - ph) + x * np.log(ph))
c = st.columns(3)
c[0].metric("Violaciones observadas", f"{x} de {n}")
c[1].metric("Esperadas", f"{pe * n:.1f}")
c[2].metric("Kupiec valor p", f"{stats.chi2.sf(lr, 1):.3f}", "calibrado" if stats.chi2.sf(lr, 1) > 0.05 else "mal calibrado",
            delta_color="off")
fig, ax = plt.subplots(figsize=(11, 4))
ax.plot(prueba["r"], color="gray", linewidth=0.5)
ax.plot(-prueba["VaR"], color="crimson", label=f"−VaR {confianza:.1%}")
ax.scatter(prueba.index[violaciones], prueba["r"][violaciones], color="crimson", s=15, zorder=3)
ax.legend(); mostrar(fig)

preguntas([
    "Compara ARCH(1) con GARCH: ¿cuál sigue mejor los clusters de volatilidad? ¿Cuál tiene menor AIC?",
    "Con GJR-GARCH, ¿γ es positivo y significativo? ¿Qué significa para las caídas del mercado?",
    "Cambia la distribución a normal: ¿pasa el VaR al 99% la prueba de Kupiec? ¿Por qué la t ayuda?",
    "Prueba con el tipo de cambio peso/dólar: ¿también hay efecto apalancamiento? ¿En qué dirección?",
])
