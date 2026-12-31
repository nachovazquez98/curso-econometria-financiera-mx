import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from statsmodels.tsa.holtwinters import ExponentialSmoothing

from comun import encabezado, mostrar, preguntas, teoria, utilidades

warnings.filterwarnings("ignore")

encabezado("📅 Suavizamiento exponencial y Holt-Winters",
           "Ajusta los parámetros de Holt-Winters a mano o deja que se optimicen, y compara contra un pronóstico ingenuo.",
           notebook="06_suavizamiento_exponencial_holt_winters.ipynb", practica="proyecto_integrador.md")

teoria(r"""
$$\ell_t = \alpha\frac{y_t}{s_{t-m}} + (1-\alpha)(\ell_{t-1}+b_{t-1}) \qquad b_t = \beta^*(\ell_t-\ell_{t-1}) + (1-\beta^*)b_{t-1}$$
$$s_t = \gamma\frac{y_t}{\ell_{t-1}+b_{t-1}} + (1-\gamma)s_{t-m} \qquad \hat y_{t+h} = (\ell_t + h\,b_t)\,s_{t+h-m}$$

$\alpha$ suaviza el **nivel**, $\beta^*$ la **pendiente** y $\gamma$ la **estacionalidad**. Valores cercanos a 1 reaccionan rápido; cercanos a 0, lento.
""")

SERIES = {
    "Remesas (millones de dólares)": ("remesas_mensual.csv", "remesas_mdd", "2010-01-01"),
    "Tarjetas de crédito (millones)": ("tarjetas_credito_mensual.csv", "tarjetas", None),
}
with st.sidebar:
    st.header("Controles")
    nombre = st.selectbox("Serie mensual", list(SERIES) + ["Subir mi CSV…"])
    if nombre == "Subir mi CSV…":
        archivo = st.file_uploader("CSV con columnas fecha y valor (mensual)", type="csv")
    tendencia = st.selectbox("Tendencia", ["add", "mul", "ninguna"])
    estacional = st.selectbox("Estacionalidad", ["mul", "add", "ninguna"])
    amortiguada = st.checkbox("Tendencia amortiguada", False, disabled=tendencia == "ninguna")
    horizonte = st.slider("Meses de prueba", 6, 36, 24)
    optimizar = st.checkbox("Optimizar α, β, γ automáticamente", True)
    alpha = st.slider("α (nivel)", 0.0, 1.0, 0.4, 0.01, disabled=optimizar)
    beta = st.slider("β* (tendencia)", 0.0, 1.0, 0.05, 0.01, disabled=optimizar or tendencia == "ninguna")
    gamma = st.slider("γ (estacionalidad)", 0.0, 1.0, 0.1, 0.01, disabled=optimizar or estacional == "ninguna")

if nombre == "Subir mi CSV…":
    if not archivo:
        st.info("Sube un CSV con dos columnas: fecha y valor.")
        st.stop()
    tabla = pd.read_csv(archivo)
    serie = pd.Series(tabla.iloc[:, 1].values, index=pd.to_datetime(tabla.iloc[:, 0])).sort_index().asfreq("MS")
else:
    archivo_csv, col, desde = SERIES[nombre]
    serie = utilidades.leer_datos(archivo_csv, parse_dates=["fecha"], index_col="fecha")[col]
    serie = serie[desde:] if desde else serie
    serie = serie / 1e6 if col == "tarjetas" else serie
    serie.index.freq = "MS"

serie = serie.interpolate()
ent, pru = serie.iloc[:-horizonte], serie.iloc[-horizonte:]
modelo = ExponentialSmoothing(ent, trend=None if tendencia == "ninguna" else tendencia,
                              seasonal=None if estacional == "ninguna" else estacional, seasonal_periods=12,
                              damped_trend=amortiguada and tendencia != "ninguna")
if optimizar:
    ajuste = modelo.fit()
else:
    ajuste = modelo.fit(smoothing_level=alpha,
                        smoothing_trend=beta if tendencia != "ninguna" else None,
                        smoothing_seasonal=gamma if estacional != "ninguna" else None, optimized=False)
pron = ajuste.forecast(horizonte)
ingenuo = serie.shift(12).iloc[-horizonte:]


def rmse(a, b):
    return float(np.sqrt(np.mean((a - b) ** 2)))


c = st.columns(4)
c[0].metric("α", f"{ajuste.params['smoothing_level']:.3f}")
c[1].metric("RMSE Holt-Winters", f"{rmse(pru, pron):,.1f}")
c[2].metric("RMSE ingenuo estacional", f"{rmse(pru, ingenuo):,.1f}")
c[3].metric("MAPE Holt-Winters", f"{np.mean(np.abs((pru - pron) / pru)) * 100:.1f}%")

fig, ax = plt.subplots(figsize=(11, 5))
ax.plot(ent.iloc[-72:], color="black", label="Entrenamiento")
ax.plot(pru, color="gray", label="Prueba (real)")
ax.plot(ajuste.fittedvalues.iloc[-72:], color="steelblue", alpha=0.7, label="Ajuste")
ax.plot(pron, color="red", linestyle="--", label="Pronóstico Holt-Winters")
ax.plot(ingenuo, color="orange", linestyle=":", label="Ingenuo estacional")
ax.axvline(pru.index[0], color="gray", linestyle=":")
ax.legend(); ax.set_title(nombre)
mostrar(fig)

preguntas([
    "Desactiva la optimización y pon α = 0.95: ¿qué le pasa al ajuste? ¿Y al pronóstico?",
    "Con γ = 0 la estacionalidad queda fija. ¿Empeora el pronóstico de las remesas?",
    "¿Qué combinación de tendencia y estacionalidad da el menor RMSE? ¿Coincide con la del notebook?",
    "Con las tarjetas de crédito, ¿Holt-Winters le gana al ingenuo? ¿Por qué crees que pasa eso?",
])
