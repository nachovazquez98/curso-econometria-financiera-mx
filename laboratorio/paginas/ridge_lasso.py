import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.linear_model import Lasso, LinearRegression, Ridge
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from comun import encabezado, mostrar, precios, preguntas, teoria, utilidades

encabezado("⚖️ Ridge y LASSO",
           "Mueve la penalización α y observa cómo se encogen (Ridge) o desaparecen (LASSO) los coeficientes de un "
           "modelo del IPC con variables redundantes.",
           notebook="13_ridge_y_lasso.ipynb")

teoria(r"""
$$\text{Ridge: } \min \sum (y-\hat y)^2 + \alpha\sum\beta_j^2 \qquad \text{LASSO: } \min \tfrac{1}{2n}\sum (y-\hat y)^2 + \alpha\sum|\beta_j|$$

Ridge **encoge** todos los coeficientes; LASSO puede llevarlos **exactamente a cero** (selección de variables). Hay que estandarizar.
""")

with st.sidebar:
    st.header("Controles")
    metodo = st.radio("Método", ["Ridge", "LASSO"], horizontal=True)
    log_alpha = st.slider("log10(α)", -3.0, 3.7, 1.0, 0.1)
alpha = 10 ** log_alpha

macro = utilidades.leer_datos("banxico_mensual.csv", parse_dates=["fecha"], index_col="fecha")
mercados = precios(["^MXX", "^GSPC", "^IXIC"], "2019-05-01", "2024-10-01", "1mo")
mercados.columns = ["IPC", "SP500", "NASDAQ"]
mercados.index = mercados.index.to_period("M").to_timestamp()
datos = mercados.join(macro[["FIX", "Inflacion", "Inflacion_subyacente", "Crecimiento_IGAE"]], how="inner").dropna()
variables = ["FIX", "Inflacion", "Inflacion_subyacente", "Crecimiento_IGAE", "SP500", "NASDAQ"]
corte = int(len(datos) * 0.7)
X_ent, X_pru = datos[variables].iloc[:corte], datos[variables].iloc[corte:]
y_ent, y_pru = datos["IPC"].iloc[:corte], datos["IPC"].iloc[corte:]


def estimar(est):
    return Pipeline([("e", StandardScaler()), ("m", est)]).fit(X_ent, y_ent)


def rmse(m, X, y):
    return float(np.sqrt(np.mean((y - m.predict(X)) ** 2)))


Clase = Ridge if metodo == "Ridge" else (lambda alpha: Lasso(alpha=alpha, max_iter=50_000))
modelo = estimar(Clase(alpha=alpha))
mco = estimar(LinearRegression())

c = st.columns(4)
c[0].metric("α", f"{alpha:,.3g}")
c[1].metric("RMSE prueba (penalizado)", f"{rmse(modelo, X_pru, y_pru):,.0f}")
c[2].metric("RMSE prueba (MCO)", f"{rmse(mco, X_pru, y_pru):,.0f}")
c[3].metric("Variables usadas", int(np.sum(np.abs(modelo.named_steps['m'].coef_) > 1e-6)))

alphas = np.logspace(-3, 3.7, 60)
trayectoria = pd.DataFrame([estimar(Clase(alpha=a)).named_steps["m"].coef_ for a in alphas], index=alphas, columns=variables)
col1, col2 = st.columns([3, 2])
with col1:
    fig, ax = plt.subplots(figsize=(8, 5))
    trayectoria.plot(ax=ax, logx=True)
    ax.axvline(alpha, color="black", linestyle="--"); ax.axhline(0, color="gray", linewidth=0.6)
    ax.set_xlabel("α"); ax.set_title(f"Trayectoria de coeficientes ({metodo})"); mostrar(fig)
with col2:
    tabla = pd.DataFrame({"MCO": mco.named_steps["m"].coef_, metodo: modelo.named_steps["m"].coef_}, index=variables)
    st.dataframe(tabla.style.format("{:,.0f}"))
    st.caption("Coeficientes estandarizados: puntos del IPC por cada desviación estándar de la variable.")

preguntas([
    "Con α muy pequeño, ¿los coeficientes se parecen a los de MCO? ¿Qué pasa con S&P 500 y NASDAQ?",
    "Con LASSO, ¿en qué orden salen las variables al subir α? ¿Cuál es la última en salir?",
    "¿Qué α da el menor RMSE de prueba? ¿Es mejor que MCO?",
    "¿Por qué Ridge nunca deja un coeficiente exactamente en cero?",
])
