import streamlit as st

from comun import REPO

st.title("📊 Laboratorio · Curso de Econometría Financiera MX")
st.write(
    "Este laboratorio **complementa** los notebooks del curso: aquí puedes mover parámetros, cambiar de activo "
    "y ver de inmediato qué pasa, sin escribir ni ejecutar código. Los notebooks siguen siendo el material "
    "académico principal, con la teoría completa, el código paso a paso y los ejercicios."
)

st.info(f"¿Estudias por tu cuenta? Sigue la [guía de estudio]({REPO}/blob/main/GUIA_DE_ESTUDIO.md): plan de 16 semanas, "
        "qué página del laboratorio usar cada semana y autoevaluación con respuestas.", icon="📖")

st.subheader("Cómo usarlo")
st.markdown(
    """
1. **Lee la teoría** en el notebook del tema (cada página tiene la liga).
2. **Experimenta** en la página del laboratorio: cambia los controles de la izquierda y responde las *preguntas guía*.
3. **Formaliza** lo que observaste resolviendo la práctica correspondiente en un notebook propio.
"""
)

st.subheader("Mapa del laboratorio")
st.markdown(
    f"""
| Página | Qué puedes explorar | Notebook |
|---|---|---|
| 📈 Rendimientos y volatilidad | Volatilidad móvil, colas pesadas, Bollinger, cruce de medias | [01]({REPO}/blob/main/notebooks/01_rendimientos_y_volatilidad.ipynb) |
| 📐 Regresión y beta | Beta de una acción y cómo cambia en el tiempo | [02]({REPO}/blob/main/notebooks/02_regresion_lineal.ipynb) |
| 💼 Portafolio de Markowitz | Frontera eficiente, Sharpe, tus propios pesos | [03]({REPO}/blob/main/notebooks/03_portafolio_markowitz.ipynb) |
| 🔁 Procesos y estacionariedad | Ruido blanco, AR, MA, caminata aleatoria y pruebas de raíz unitaria | [08]({REPO}/blob/main/notebooks/08_estacionariedad_y_arima.ipynb) |
| 📅 Holt-Winters | α, β, γ a mano, tipos de tendencia y estacionalidad | [06]({REPO}/blob/main/notebooks/06_suavizamiento_exponencial_holt_winters.ipynb) |
| 📉 ARIMA | Identificación, estimación, diagnóstico y pronóstico | [08]({REPO}/blob/main/notebooks/08_estacionariedad_y_arima.ipynb) |
| 🎯 Clasificación con KNN | Frontera de decisión, k, escalado, SMOTE, umbral | [09]({REPO}/blob/main/notebooks/09_knn.ipynb) |
| 🧩 PCA y clustering | Componentes principales y grupos de emisoras | [10]({REPO}/blob/main/notebooks/10_pca.ipynb), [11]({REPO}/blob/main/notebooks/11_kmeans_y_texto.ipynb) |
| ⚖️ Ridge y LASSO | Cómo la penalización encoge y elimina coeficientes | [13]({REPO}/blob/main/notebooks/13_ridge_y_lasso.ipynb) |
| 🌪️ GARCH y VaR | Volatilidad condicional, apalancamiento, backtesting del VaR | [14]({REPO}/blob/main/notebooks/14_volatilidad_arch_garch.ipynb) |
| 🕸️ VAR y Granger | Causalidad de Granger e impulso-respuesta | [15]({REPO}/blob/main/notebooks/15_var_y_causalidad_granger.ipynb) |
| 🔗 Cointegración | Regresión espuria, equilibrio de largo plazo, pares | [16]({REPO}/blob/main/notebooks/16_cointegracion_y_vecm.ipynb) |
"""
)

st.subheader("Abrirlo de nuevo")
st.write(
    "El laboratorio corre en tu propia computadora. Para volver a abrirlo, haz doble clic en "
    "`iniciar_laboratorio` (`.bat` en Windows, `.command` en macOS, `.sh` en Linux) dentro de la carpeta del curso. "
    "Para cerrarlo, cierra la ventana de la terminal. Los notebooks se abren igual con `iniciar_notebooks`."
)

st.subheader("Sin internet")
st.write(
    "Si no hay conexión (o activas el **modo sin conexión** en la barra lateral), el laboratorio usa precios "
    "**sintéticos** que imitan los hechos estilizados de los mercados: clusters de volatilidad, colas pesadas, "
    "correlación entre emisoras y un ETF cointegrado con su índice. Los datos de Banxico, INEGI y CNBV vienen "
    "incluidos en el repositorio."
)
st.caption(
    "Material basado en las clases de Econometría Financiera de la Prof. Ana Lorena Jiménez Preciado "
    f"(EARF, ESE-IPN). Código MIT, contenido CC BY 4.0. [Repositorio]({REPO})."
)
