import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from imblearn.over_sampling import SMOTE
from sklearn.metrics import (ConfusionMatrixDisplay, accuracy_score, f1_score, precision_score, recall_score,
                             roc_auc_score, roc_curve)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import MinMaxScaler, RobustScaler, StandardScaler

from comun import encabezado, mostrar, preguntas, teoria, utilidades

encabezado("🎯 Clasificación con K vecinos más cercanos",
           "Observa cómo cambia la frontera de decisión de KNN al mover k, el escalado, SMOTE y el umbral. "
           "Datos sintéticos de clientes: funciona sin internet.",
           notebook="09_knn.ipynb", practica="practica_03_knn.md")

teoria(r"""
KNN clasifica un punto nuevo por **votación** de sus $k$ vecinos más cercanos.

- $k$ pequeño → frontera muy irregular (**sobreajuste**). $k$ grande → frontera suave (**subajuste**).
- Como usa distancias, **hay que escalar** las variables.
- **Precisión** = VP / (VP + FP). **Sensibilidad** = VP / (VP + FN). **F1** = su media armónica.
- **SMOTE** crea ejemplos sintéticos de la clase minoritaria, solo en entrenamiento.
""")

with st.sidebar:
    st.header("Controles")
    k = st.slider("Número de vecinos k", 1, 75, 11, 2)
    escalado = st.selectbox("Escalado", ["StandardScaler", "MinMaxScaler", "RobustScaler", "Sin escalar"])
    pesos = st.radio("Peso de los vecinos", ["uniform", "distance"], horizontal=True)
    usar_smote = st.checkbox("Aplicar SMOTE al entrenamiento", False)
    umbral = st.slider("Umbral de probabilidad para predecir 'con tarjeta'", 0.05, 0.95, 0.5, 0.05)

clientes = utilidades.leer_datos("clientes_tarjeta_sintetico.csv")
X = clientes[["edad", "ingreso_mensual"]].values
y = clientes["tiene_tarjeta"].values
X_ent, X_pru, y_ent, y_pru = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)

escalador = {"StandardScaler": StandardScaler(), "MinMaxScaler": MinMaxScaler(),
             "RobustScaler": RobustScaler(), "Sin escalar": None}[escalado]
if escalador is not None:
    escalador.fit(X_ent)
transformar = (lambda A: escalador.transform(A)) if escalador is not None else (lambda A: A)
Xe, ye = transformar(X_ent), y_ent
if usar_smote:
    Xe, ye = SMOTE(random_state=42).fit_resample(Xe, ye)
modelo = KNeighborsClassifier(n_neighbors=k, weights=pesos).fit(Xe, ye)
prob = modelo.predict_proba(transformar(X_pru))[:, 1]
pred = (prob >= umbral).astype(int)

c = st.columns(5)
c[0].metric("Exactitud", f"{accuracy_score(y_pru, pred):.2f}")
c[1].metric("Precisión", f"{precision_score(y_pru, pred, zero_division=0):.2f}")
c[2].metric("Sensibilidad", f"{recall_score(y_pru, pred):.2f}")
c[3].metric("F1", f"{f1_score(y_pru, pred):.2f}")
c[4].metric("AUC", f"{roc_auc_score(y_pru, prob):.2f}")

col1, col2 = st.columns([3, 2])
with col1:
    xx, yy = np.meshgrid(np.linspace(18, 70, 200), np.linspace(X[:, 1].min(), np.percentile(X[:, 1], 99), 200))
    malla = np.c_[xx.ravel(), yy.ravel()]
    zz = modelo.predict_proba(transformar(malla))[:, 1].reshape(xx.shape)
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.contourf(xx, yy, zz, levels=20, cmap="RdBu_r", alpha=0.35)
    ax.contour(xx, yy, zz, levels=[umbral], colors="black", linewidths=2)
    ax.scatter(X_pru[:, 0], X_pru[:, 1], c=y_pru, cmap="bwr", edgecolor="k", s=25)
    ax.set_xlabel("Edad"); ax.set_ylabel("Ingreso mensual")
    ax.set_title("Frontera de decisión (línea negra) y clientes de prueba"); mostrar(fig)
with col2:
    fig, ax = plt.subplots(figsize=(4.5, 4))
    ConfusionMatrixDisplay.from_predictions(y_pru, pred, display_labels=["Sin", "Con"], cmap="Blues", ax=ax, colorbar=False)
    ax.grid(False); ax.set_title("Matriz de confusión"); mostrar(fig)
    fpr, tpr, _ = roc_curve(y_pru, prob)
    fig, ax = plt.subplots(figsize=(4.5, 4))
    ax.plot(fpr, tpr); ax.plot([0, 1], [0, 1], "--", color="gray")
    ax.set_xlabel("Tasa de falsos positivos"); ax.set_ylabel("Tasa de verdaderos positivos"); ax.set_title("Curva ROC")
    mostrar(fig)

preguntas([
    "Pon k = 1: ¿cómo se ve la frontera? ¿Qué pasa con la exactitud de prueba?",
    "Elige 'Sin escalar': ¿por qué la frontera queda casi horizontal? ¿Qué variable domina la distancia?",
    "Activa SMOTE: ¿qué métrica sube y cuál baja?",
    "Baja el umbral a 0.3: ¿cómo cambian la precisión y la sensibilidad? ¿Cambia el AUC? ¿Por qué?",
])
