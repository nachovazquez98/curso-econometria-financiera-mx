import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from arch.unitroot import PhillipsPerron
from scipy import stats
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.stats.diagnostic import acorr_ljungbox, het_arch
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.stattools import adfuller, kpss

from comun import encabezado, mostrar, precios, preguntas, selector_fechas, selector_ticker, teoria

warnings.filterwarnings("ignore")

encabezado("📉 Modelos ARIMA (Box-Jenkins)",
           "Recorre la metodología de Box y Jenkins con el activo que elijas: identificación, estimación, "
           "diagnóstico y pronóstico.",
           notebook="08_estacionariedad_y_arima.ipynb", practica="practica_02_arima.md")

teoria(r"""
**ARIMA(p, d, q):** un ARMA(p, q) sobre la serie diferenciada $d$ veces. Con el log-precio y $d = 1$, el modelo describe los rendimientos.

1. **Identificar:** pruebas de raíz unitaria para elegir $d$; ACF y PACF para proponer $p$ y $q$.
2. **Estimar** por máxima verosimilitud.
3. **Diagnosticar:** los residuales deben parecer ruido blanco (Ljung-Box).
4. **Pronosticar** y comparar contra la caminata aleatoria.
""")

with st.sidebar:
    st.header("Controles")
    ticker = selector_ticker("Activo", "arima_ticker")
    inicio, fin = selector_fechas("arima", pd.Timestamp("2018-01-01"))
    p = st.slider("p (orden AR)", 0, 5, 1)
    d = st.slider("d (diferencias)", 0, 2, 1)
    q = st.slider("q (orden MA)", 0, 5, 1)
    horizonte = st.slider("Días a pronosticar", 5, 60, 20)

datos = precios(ticker, inicio, fin)
if datos.empty:
    st.error("No hay datos.")
    st.stop()
log_p = np.log(datos.iloc[:, 0].dropna())
rend = log_p.diff().dropna() * 100

st.subheader("1. Identificación")


def pruebas(s):
    return {"ADF p": adfuller(s)[1], "PP p": PhillipsPerron(s).pvalue, "KPSS p": kpss(s, nlags="auto")[1]}


st.dataframe(pd.DataFrame({"log(precio)": pruebas(log_p), "rendimiento": pruebas(rend)}).T.style.format("{:.4f}"))
st.caption("ADF y PP: H0 = raíz unitaria. KPSS: H0 = estacionaria.")
serie_id = log_p.diff(d).dropna() if d > 0 else log_p
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 3.5))
plot_acf(serie_id, lags=20, zero=False, ax=a1, title=f"ACF de la serie con d = {d}")
plot_pacf(serie_id, lags=20, zero=False, ax=a2, title=f"PACF de la serie con d = {d}", method="ywm")
fig.tight_layout(); mostrar(fig)

st.subheader(f"2. Estimación de ARIMA({p},{d},{q})")
y = log_p.reset_index(drop=True)
ajuste = ARIMA(y, order=(p, d, q)).fit()
caminata = ARIMA(y, order=(0, 1, 0)).fit()
c = st.columns(3)
c[0].metric("AIC del modelo", f"{ajuste.aic:,.1f}")
c[1].metric("AIC caminata aleatoria", f"{caminata.aic:,.1f}")
c[2].metric("Mejor por AIC", "Tu modelo" if ajuste.aic < caminata.aic else "Caminata aleatoria")
with st.expander("Coeficientes estimados"):
    st.dataframe(pd.DataFrame({"coeficiente": ajuste.params, "valor p": ajuste.pvalues}).style.format("{:.4f}"))

st.subheader("3. Diagnóstico de residuales")
resid = pd.Series(ajuste.resid[max(d, 1):].values) * 100
diag = pd.DataFrame({
    "valor p": [acorr_ljungbox(resid, lags=[10])["lb_pvalue"].iloc[0], het_arch(resid, nlags=10)[1],
                stats.jarque_bera(resid).pvalue]},
    index=["Ljung-Box (no autocorrelación)", "ARCH-LM (homocedasticidad)", "Jarque-Bera (normalidad)"])
diag["¿se cumple?"] = np.where(diag["valor p"] > 0.05, "Sí", "No")
st.dataframe(diag.style.format({"valor p": "{:.4f}"}))
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 3.5))
a1.plot(resid, linewidth=0.5); a1.set_title("Residuales (%)")
plot_acf(resid ** 2, lags=20, zero=False, ax=a2, title="ACF de los residuales al cuadrado")
fig.tight_layout(); mostrar(fig)

st.subheader("4. Pronóstico")
pron = ajuste.get_forecast(horizonte)
fechas = pd.bdate_range(log_p.index[-1] + pd.Timedelta(days=1), periods=horizonte)
ic = np.exp(pron.conf_int(alpha=0.05))
fig, ax = plt.subplots(figsize=(11, 4.5))
ax.plot(np.exp(log_p.iloc[-250:]), color="black", label="Precio")
ax.plot(fechas, np.exp(pron.predicted_mean.values), color="red", label="Pronóstico")
ax.fill_between(fechas, ic.iloc[:, 0], ic.iloc[:, 1], color="red", alpha=0.15, label="Intervalo 95%")
ax.legend(); mostrar(fig)

preguntas([
    "¿El log-precio es estacionario? ¿Y los rendimientos? ¿Qué valor de d sugieren las pruebas?",
    "Prueba d = 0 con el log-precio: ¿qué pasa con el pronóstico?",
    "Busca el (p, q) con menor AIC. ¿Le gana mucho a la caminata aleatoria?",
    "Los residuales casi nunca pasan la prueba ARCH-LM. ¿Qué modelo del Módulo IV resolvería eso?",
])
