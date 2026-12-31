import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from scipy import stats

from comun import encabezado, mostrar, precios, preguntas, selector_fechas, selector_ticker, teoria

encabezado("📈 Rendimientos y volatilidad",
           "Explora cómo se comportan los rendimientos de un activo: su volatilidad cambiante, sus colas pesadas "
           "y dos herramientas de análisis técnico.",
           notebook="01_rendimientos_y_volatilidad.ipynb")

teoria(r"""
- **Rendimiento logarítmico:** $r_t = \ln(P_t / P_{t-1})$. Se suma en el tiempo.
- **Volatilidad anualizada:** $\sigma_{anual} = \sigma_{diaria}\sqrt{252}$.
- **Bandas de Bollinger:** $SMA_t(n) \pm k\,\sigma_t(n)$.
- **Curtosis en exceso > 0** → colas más pesadas que la normal: los eventos extremos son más frecuentes.
""")

with st.sidebar:
    st.header("Controles")
    ticker = selector_ticker("Activo", "rend_ticker")
    inicio, fin = selector_fechas("rend")
    ventana = st.slider("Ventana de volatilidad móvil (días)", 5, 120, 21)

serie = precios(ticker, inicio, fin)
if serie.empty:
    st.error("No hay datos para ese activo y periodo.")
    st.stop()
p = serie.iloc[:, 0].dropna()
r = np.log(p / p.shift(1)).dropna()

c = st.columns(4)
c[0].metric("Rendimiento anual medio", f"{r.mean() * 252:.1%}")
c[1].metric("Volatilidad anual", f"{r.std() * np.sqrt(252):.1%}")
c[2].metric("Asimetría", f"{stats.skew(r):.2f}")
c[3].metric("Curtosis en exceso", f"{stats.kurtosis(r):.2f}")

pestanas = st.tabs(["Precio y volatilidad", "Distribución", "Bandas de Bollinger", "Cruce de medias"])

with pestanas[0]:
    fig, ejes = plt.subplots(3, 1, figsize=(11, 8), sharex=True)
    ejes[0].plot(p, color="navy"); ejes[0].set_title("Precio")
    ejes[1].plot(r, color="seagreen", linewidth=0.5); ejes[1].set_title("Rendimiento logarítmico diario")
    ejes[2].plot(r.rolling(ventana).std() * np.sqrt(252), color="crimson")
    ejes[2].set_title(f"Volatilidad anualizada (ventana de {ventana} días)")
    fig.tight_layout(); mostrar(fig)

with pestanas[1]:
    bins = st.slider("Número de barras del histograma", 10, 200, 80)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.5))
    a1.hist(r, bins=bins, density=True, color="steelblue", alpha=0.7)
    x = np.linspace(r.min(), r.max(), 300)
    a1.plot(x, stats.norm.pdf(x, r.mean(), r.std()), color="red", label="Normal")
    a1.legend(); a1.set_title("Histograma vs normal")
    stats.probplot(r, dist="norm", plot=a2); a2.set_title("Gráfico Q-Q")
    fig.tight_layout(); mostrar(fig)
    jb = stats.jarque_bera(r)
    st.write(f"**Jarque-Bera:** estadístico = {jb.statistic:,.1f}, valor p = {jb.pvalue:.2e} → "
             + ("se **rechaza** la normalidad." if jb.pvalue < 0.05 else "no se rechaza la normalidad."))

with pestanas[2]:
    c1, c2 = st.columns(2)
    n = c1.slider("Periodos de la media (n)", 5, 100, 20)
    k = c2.slider("Desviaciones estándar (k)", 0.5, 4.0, 2.0, 0.5)
    media, desv = p.rolling(n).mean(), p.rolling(n).std()
    ultimo = p.iloc[-500:]
    fig, ax = plt.subplots(figsize=(11, 4.5))
    ax.plot(ultimo, color="navy", linewidth=1, label="Precio")
    ax.plot(media.loc[ultimo.index], color="darkorange", label=f"SMA({n})")
    ax.fill_between(ultimo.index, (media - k * desv).loc[ultimo.index], (media + k * desv).loc[ultimo.index],
                    color="gray", alpha=0.25, label=f"±{k}σ")
    ax.legend(); ax.set_title("Bandas de Bollinger (últimos 500 días)"); mostrar(fig)
    fuera = ((p > media + k * desv) | (p < media - k * desv)).mean()
    st.write(f"Días fuera de las bandas: **{fuera:.1%}** (con normalidad y k = 2 esperaríamos cerca de 5%).")

with pestanas[3]:
    c1, c2, c3 = st.columns(3)
    corta = c1.slider("Media corta", 2, 50, 5)
    larga = c2.slider("Media larga", 10, 250, 21)
    comision = c3.slider("Comisión por operación (%)", 0.0, 1.0, 0.0, 0.05) / 100
    if corta >= larga:
        st.warning("La media corta debe ser menor que la larga.")
        st.stop()
    senal = (p.rolling(corta).mean() > p.rolling(larga).mean()).astype(int)
    rs = p.pct_change()
    cambios = senal.diff().abs().fillna(0)
    estrategia = senal.shift(1) * rs - cambios.shift(1) * comision
    datos = pd.DataFrame({"Comprar y mantener": rs, "Cruce de medias": estrategia}).dropna().iloc[larga:]
    fig, ax = plt.subplots(figsize=(11, 4.5))
    (1 + datos).cumprod().plot(ax=ax)
    ax.set_title("Valor de $1 invertido"); mostrar(fig)
    tabla = pd.DataFrame({c: {"Rend. anual": datos[c].mean() * 252, "Volatilidad": datos[c].std() * np.sqrt(252),
                              "Rend. total": (1 + datos[c]).prod() - 1} for c in datos})
    st.dataframe(tabla.style.format("{:.1%}"))
    st.caption(f"Operaciones realizadas: {int(cambios.sum())}. La señal se aplica al día siguiente para no 'ver el futuro'.")

preguntas([
    "¿En qué periodos se dispara la volatilidad móvil? ¿Coinciden con eventos que conozcas?",
    "Cambia de activo: ¿todos tienen curtosis en exceso positiva?",
    "Con k = 2, ¿el porcentaje de días fuera de las bandas es cercano a 5%? ¿Qué te dice eso de la normalidad?",
    "Encuentra una combinación de medias que gane a comprar y mantener. ¿Sigue ganando si subes la comisión o cambias el periodo?",
])
