import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.tsa.stattools import adfuller, kpss

from comun import encabezado, mostrar, preguntas, teoria

warnings.filterwarnings("ignore")

encabezado("🔁 Procesos estocásticos y estacionariedad",
           "Simula procesos de series de tiempo y observa su ACF, su PACF y el resultado de las pruebas de raíz "
           "unitaria. Todos los datos son simulados: funciona sin internet.",
           notebook="08_estacionariedad_y_arima.ipynb")

teoria(r"""
| Proceso | Ecuación | ¿Estacionario? |
|---|---|---|
| Ruido blanco | $y_t = \varepsilon_t$ | Sí |
| AR(1) | $y_t = \phi\,y_{t-1} + \varepsilon_t$ | Si $|\phi| < 1$ |
| MA(1) | $y_t = \varepsilon_t + \theta\,\varepsilon_{t-1}$ | Siempre |
| Caminata aleatoria | $y_t = \delta + y_{t-1} + \varepsilon_t$ | No (raíz unitaria) |

**Identificación:** en un AR(p) la **PACF** se corta después del rezago $p$; en un MA(q) la **ACF** se corta después de $q$.
**ADF:** $H_0$ = raíz unitaria. **KPSS:** $H_0$ = estacionaria.
""")

with st.sidebar:
    st.header("Controles")
    proceso = st.selectbox("Proceso", ["Ruido blanco", "AR(1)", "AR(2)", "MA(1)", "ARMA(1,1)", "Caminata aleatoria"])
    phi1 = st.slider("φ1", -1.0, 1.0, 0.7, 0.05) if proceso in ("AR(1)", "AR(2)", "ARMA(1,1)") else 0.0
    phi2 = st.slider("φ2", -1.0, 1.0, -0.3, 0.05) if proceso == "AR(2)" else 0.0
    theta = st.slider("θ", -1.0, 1.0, 0.6, 0.05) if proceso in ("MA(1)", "ARMA(1,1)") else 0.0
    deriva = st.slider("Deriva δ", -0.2, 0.2, 0.0, 0.01) if proceso == "Caminata aleatoria" else 0.0
    n = st.slider("Número de observaciones", 100, 3000, 500, 100)
    semilla = st.number_input("Semilla aleatoria", 0, 9999, 42)

rng = np.random.default_rng(int(semilla))
e = rng.standard_normal(n + 100)
y = np.zeros(n + 100)
for t in range(2, n + 100):
    if proceso == "Ruido blanco":
        y[t] = e[t]
    elif proceso == "Caminata aleatoria":
        y[t] = deriva + y[t - 1] + e[t]
    else:
        y[t] = phi1 * y[t - 1] + phi2 * y[t - 2] + e[t] + theta * e[t - 1]
y = pd.Series(y[100:])   # se descartan 100 observaciones iniciales

if proceso == "AR(2)" and not (phi1 + phi2 < 1 and phi2 - phi1 < 1 and abs(phi2) < 1):
    st.warning("Con estos φ el AR(2) **no es estacionario**: la serie explota o tiene raíz unitaria.")
if proceso in ("AR(1)", "ARMA(1,1)") and abs(phi1) >= 1:
    st.warning("Con |φ1| ≥ 1 el proceso **no es estacionario**.")

fig, ax = plt.subplots(figsize=(11, 3.5))
ax.plot(y, linewidth=0.8)
ax.set_title(f"Serie simulada: {proceso}")
mostrar(fig)

fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 3.5))
plot_acf(y, lags=30, ax=a1, zero=False, title="ACF")
plot_pacf(y, lags=30, ax=a2, zero=False, title="PACF", method="ywm")
fig.tight_layout()
mostrar(fig)

if np.isfinite(y).all() and y.std() < 1e10:
    p_adf = adfuller(y)[1]
    p_kpss = kpss(y, nlags="auto")[1]
    c = st.columns(3)
    c[0].metric("ADF valor p", f"{p_adf:.3f}", "rechaza raíz unitaria" if p_adf < 0.05 else "no rechaza", delta_color="off")
    c[1].metric("KPSS valor p", f"{p_kpss:.3f}", "rechaza estacionariedad" if p_kpss < 0.05 else "no rechaza", delta_color="off")
    estacionaria = p_adf < 0.05 and p_kpss > 0.05
    c[2].metric("Conclusión conjunta", "Estacionaria" if estacionaria else "No estacionaria / dudosa")
else:
    st.error("La serie explotó numéricamente: es un proceso explosivo.")

preguntas([
    "Con AR(1), sube φ1 de 0.5 a 0.95 y luego a 1.0. ¿Cómo cambian la serie, la ACF y la prueba ADF?",
    "Compara la PACF de un AR(1) con la ACF de un MA(1): ¿dónde se 'corta' cada una?",
    "Con la caminata aleatoria, cambia la semilla varias veces: ¿parece que tiene tendencias aunque δ = 0?",
    "Con n = 100, ¿las pruebas aciertan siempre? ¿Y con n = 3000? ¿Qué te dice sobre la potencia de las pruebas?",
])
