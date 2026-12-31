import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

from comun import encabezado, mostrar, precios, preguntas, selector_fechas, teoria

encabezado("🧩 PCA y clustering",
           "Primero, la intuición de PCA con dos variables simuladas. Después, componentes principales y grupos "
           "de las emisoras del IPC.",
           notebook="10_pca.ipynb", practica="practica_04_pca_y_clustering.md")

teoria(r"""
**PCA:** los componentes son los eigenvectores de la matriz de covarianzas; cada eigenvalor es la varianza en esa dirección.

**K-means:** minimiza la inercia $\sum_k\sum_{x_i\in C_k}\lVert x_i-\mu_k\rVert^2$. Se elige $K$ con el codo y la **silueta** $s_i = (b_i - a_i)/\max(a_i, b_i)$.
""")

pestanas = st.tabs(["Intuición de PCA", "PCA de emisoras", "K-means de emisoras"])

with pestanas[0]:
    rho = st.slider("Correlación entre las dos variables", -0.99, 0.99, 0.8, 0.01)
    rng = np.random.default_rng(0)
    datos = rng.multivariate_normal([0, 0], [[1, rho], [rho, 1]], 400)
    pca2 = PCA().fit(datos)
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.scatter(datos[:, 0], datos[:, 1], alpha=0.4, s=10)
    for i, color in enumerate(["red", "green"]):
        v = pca2.components_[i] * np.sqrt(pca2.explained_variance_[i]) * 2
        ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(color=color, width=2))
    ax.set_aspect("equal"); ax.set_xlim(-4, 4); ax.set_ylim(-4, 4)
    ax.set_title(f"CP1 explica {pca2.explained_variance_ratio_[0]:.0%} de la varianza")
    col1, col2 = st.columns([2, 1])
    with col1:
        mostrar(fig)
    with col2:
        st.write("**Eigenvalores:**", np.round(pca2.explained_variance_, 3))
        st.write("**Eigenvectores (filas):**")
        st.write(np.round(pca2.components_, 3))

TICKERS = ["AC.MX", "ALPEKA.MX", "AMXB.MX", "ASURB.MX", "BIMBOA.MX", "BOLSAA.MX", "CEMEXCPO.MX", "CUERVO.MX",
           "FEMSAUBD.MX", "GAPB.MX", "GCARSOA1.MX", "GENTERA.MX", "GMEXICOB.MX", "GRUMAB.MX", "KIMBERA.MX",
           "KOFUBL.MX", "LABB.MX", "MEGACPO.MX", "ORBIA.MX", "PINFRA.MX", "VESTA.MX", "WALMEX.MX", "BBAJIOO.MX",
           "VOLARA.MX", "GFNORTEO.MX", "GFINBURO.MX", "OMAB.MX", "CHDRAUIB.MX", "Q.MX"]
with st.sidebar:
    st.header("Emisoras")
    inicio, fin = selector_fechas("pca", pd.Timestamp("2023-01-01"), pd.Timestamp("2024-10-15"))

precios_ipc = precios(TICKERS, inicio, fin).ffill().dropna(axis=1, thresh=200).dropna()
rend = np.log(precios_ipc / precios_ipc.shift(1)).dropna()
rend.columns = rend.columns.str.replace(".MX", "", regex=False)

with pestanas[1]:
    pca = PCA().fit(StandardScaler().fit_transform(rend))
    fig, ax = plt.subplots(figsize=(10, 4))
    k = min(15, len(pca.explained_variance_ratio_))
    ax.bar(range(1, k + 1), pca.explained_variance_ratio_[:k])
    ax.plot(range(1, k + 1), np.cumsum(pca.explained_variance_ratio_[:k]), color="red", marker="o")
    ax.set_title("Varianza explicada por componente"); mostrar(fig)
    comp = st.radio("Ver cargas del componente", ["CP1", "CP2", "CP3"], horizontal=True)
    cargas = pd.Series(pca.components_[int(comp[-1]) - 1], index=rend.columns).sort_values()
    fig, ax = plt.subplots(figsize=(10, 6))
    cargas.plot(kind="barh", ax=ax, color="steelblue"); ax.set_title(f"Cargas del {comp}"); mostrar(fig)

with pestanas[2]:
    K = st.slider("Número de grupos K", 2, 8, 4)
    caract = pd.DataFrame({"rendimiento": rend.mean() * 252, "volatilidad": rend.std() * np.sqrt(252)})
    Xc = StandardScaler().fit_transform(caract)
    km = KMeans(n_clusters=K, n_init=20, random_state=42).fit(Xc)
    st.metric("Silueta promedio", f"{silhouette_score(Xc, km.labels_):.3f}")
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(caract["volatilidad"], caract["rendimiento"], c=km.labels_, cmap="tab10", s=60)
    for e, f in caract.iterrows():
        ax.annotate(e, (f["volatilidad"], f["rendimiento"]), fontsize=8, xytext=(3, 3), textcoords="offset points")
    ax.set_xlabel("Volatilidad anual"); ax.set_ylabel("Rendimiento anual"); ax.set_title("Grupos K-means")
    mostrar(fig)

preguntas([
    "En la intuición de PCA, ¿qué pasa con la varianza del CP1 cuando la correlación se acerca a 0? ¿Y a ±1?",
    "En las emisoras, ¿todas las cargas del CP1 tienen el mismo signo? ¿Qué representa ese componente?",
    "¿Qué emisoras destacan en el CP2? ¿Comparten sector?",
    "¿Qué K da la mayor silueta? ¿Los grupos tienen sentido para armar un portafolio diversificado?",
])
