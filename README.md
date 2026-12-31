# Curso de Econometría Financiera MX

Curso abierto de **econometría financiera y administración de riesgos** en Python y en español, con datos de México: Bolsa Mexicana de Valores (BMV), Banco de México, INEGI y CNBV.

El repositorio tiene dos partes que se complementan:

- **Notebooks** (material académico): 17 notebooks en cuatro módulos. Cada uno explica la intuición y las fórmulas, implementa los métodos paso a paso, interpreta los resultados y termina con ejercicios y referencias.
- **Laboratorio interactivo** (Streamlit): una aplicación web para experimentar con cada tema moviendo parámetros, sin escribir ni ejecutar código.

Todo funciona **sin internet**: si no hay conexión, se usan datos sintéticos que imitan el comportamiento de los mercados.

> Basado en las clases de *Econometría Financiera* de la Prof. **Ana Lorena Jiménez Preciado**, Especialidad en Administración de Riesgos Financieros, ESE-IPN. Ver [CREDITOS.md](CREDITOS.md).

## Empieza aquí

Este repositorio es **un solo curso completo** para aprender econometría financiera y riesgos por tu cuenta, con todo en un mismo lugar:

| Parte | Para qué sirve |
|---|---|
| 📖 [Guía de estudio](GUIA_DE_ESTUDIO.md) | **Punto de partida.** Requisitos previos, plan de 16 semanas, método de estudio y autoevaluación con respuestas |
| 📓 [Notebooks](#contenido) | La teoría, el código paso a paso y los ejercicios. Cada uno enlaza al anterior, al siguiente y a su página del laboratorio |
| 🧪 [Laboratorio](#laboratorio-interactivo) | Experimentar con cada tema moviendo controles, sin programar |
| 📝 [Prácticas](practicas/README.md) | Aplicar lo aprendido a datos reales y un proyecto final |
| 📚 [Lecturas](lecturas/instrumentos_financieros.md) y [referencias](CREDITOS.md) | Contexto financiero y bibliografía académica |

**En tres pasos:** [instala el curso](#instalación-en-tu-computadora-3-pasos) → abre la [guía de estudio](GUIA_DE_ESTUDIO.md) → empieza por el [notebook 00](notebooks/00_python_y_datos_financieros.ipynb).

## Temario oficial y dónde se ve cada tema

El curso sigue el programa de la asignatura **Econometría Financiera** de la Especialidad en Administración de Riesgos Financieros (ESE-IPN). Su objetivo general es *dotar al estudiante de técnicas estadísticas y econométricas para el trabajo con series de tiempo, de manera que pueda analizar y simular el comportamiento de la información financiera mediante el modelado de volatilidad, y evaluar su impacto en diversos instrumentos financieros y en la cuantificación de riesgos*.

| Unidad del programa oficial | Subtemas | Notebooks |
|---|---|---|
| **1. Introducción a las series de tiempo** | Manejo de software econométrico (en el programa, GRETL; aquí, Python) | [00](notebooks/00_python_y_datos_financieros.ipynb), [01](notebooks/01_rendimientos_y_volatilidad.ipynb), [04](notebooks/04_exploracion_series_de_tiempo.ipynb) |
| **2. Predicción de rendimientos de mercado (ARMA)** | Procesos AR y MA, metodología Box-Jenkins | [08](notebooks/08_estacionariedad_y_arima.ipynb) |
| | Suavización exponencial | [06](notebooks/06_suavizamiento_exponencial_holt_winters.ipynb) |
| **3. Predicción de volatilidades** | Modelos de varianza condicional, ARCH, GARCH y E-GARCH | [14](notebooks/14_volatilidad_arch_garch.ipynb) |
| **4. Cointegración** | Causalidad en sentido de Granger, vectores autorregresivos | [15](notebooks/15_var_y_causalidad_granger.ipynb) |
| | Pruebas de cointegración, vectores con corrección de error, pruebas de hipótesis e interpretación | [16](notebooks/16_cointegracion_y_vecm.ipynb) |
| **5. Máxima verosimilitud y rendimientos de alta frecuencia** | Supuestos de máxima verosimilitud, distribuciones estimadas por MV, pruebas de hipótesis | [07](notebooks/07_maxima_verosimilitud_aic_bic.ipynb) |
| | Volatilidad realizada y datos de alta frecuencia | [14](notebooks/14_volatilidad_arch_garch.ipynb) (sección 10) |

**Temas complementarios vistos en clase** (no aparecen en el programa oficial, pero fueron parte del curso y de sus prácticas): regresión lineal y multicolinealidad ([02](notebooks/02_regresion_lineal.ipynb)), portafolios de Markowitz ([03](notebooks/03_portafolio_markowitz.ipynb)), interpolación ([05](notebooks/05_interpolacion_y_extrapolacion.ipynb)) y aprendizaje automático ([09](notebooks/09_knn.ipynb) a [13](notebooks/13_ridge_y_lasso.ipynb)).

**Evaluación del programa oficial:** 100% con trabajos continuos aplicados a situaciones de mercado. Las [prácticas](practicas/README.md) siguen ese formato. La bibliografía del programa está en [CREDITOS.md](CREDITOS.md) y se cita en cada notebook con la marca *[temario]*.

## Contenido

### Módulo I · Fundamentos

| # | Notebook | Temas |
|---|---|---|
| 00 | [Python y datos financieros](notebooks/00_python_y_datos_financieros.ipynb) | Yahoo Finance, API de Banxico, pandas con fechas, cambio de frecuencia, unión de bases |
| 01 | [Rendimientos y volatilidad](notebooks/01_rendimientos_y_volatilidad.ipynb) | Rendimientos simples y logarítmicos, volatilidad, bandas de Bollinger, cruce de medias, colas pesadas |
| 02 | [Regresión lineal](notebooks/02_regresion_lineal.ipynb) | MCO a mano, beta de una acción, regresión múltiple, VIF, entrenamiento y prueba |
| 03 | [Portafolios de Markowitz](notebooks/03_portafolio_markowitz.ipynb) | Riesgo y rendimiento de un portafolio, Monte Carlo, frontera eficiente, razón de Sharpe |

### Módulo II · Series de tiempo

| # | Notebook | Temas |
|---|---|---|
| 04 | [Exploración y descomposición](notebooks/04_exploracion_series_de_tiempo.ipynb) | Visualización, tasas de crecimiento, limpieza, estacionalidad, ACF y PACF, descomposición |
| 05 | [Interpolación y extrapolación](notebooks/05_interpolacion_y_extrapolacion.ipynb) | Lineal, Lagrange, splines cúbicos, de bimestral a mensual, extrapolación |
| 06 | [Suavizamiento exponencial y Holt-Winters](notebooks/06_suavizamiento_exponencial_holt_winters.ipynb) | SES, Holt, Holt-Winters, tendencia amortiguada, validación cruzada temporal |
| 07 | [Máxima verosimilitud, AIC y BIC](notebooks/07_maxima_verosimilitud_aic_bic.ipynb) | Estimación por MV, normal vs t de Student, selección de rezagos, razón de verosimilitudes |
| 08 | [Estacionariedad y ARIMA](notebooks/08_estacionariedad_y_arima.ipynb) | Raíz unitaria (ADF, PP, KPSS), Box-Jenkins, diagnóstico de residuales, validación, SARIMA |

### Módulo III · Aprendizaje automático

| # | Notebook | Temas |
|---|---|---|
| 09 | [K vecinos más cercanos (KNN)](notebooks/09_knn.ipynb) | Distancias, escalado, métricas de clasificación, validación cruzada, SMOTE, curva ROC |
| 10 | [Componentes principales (PCA)](notebooks/10_pca.ipynb) | Eigenvalores y eigenvectores, factor de mercado del IPC, regresión por componentes |
| 11 | [K-means y texto](notebooks/11_kmeans_y_texto.ipynb) | Codo y silueta, clustering de emisoras, dendrograma, TF-IDF, SVD, clustering de noticias |
| 12 | [DBSCAN](notebooks/12_dbscan.ipynb) | Clustering por densidad, k-distancias, ruido, países de América Latina |
| 13 | [Ridge y LASSO](notebooks/13_ridge_y_lasso.ipynb) | Penalización L1 y L2, trayectorias de coeficientes, elección de α, selección de variables |

### Módulo IV · Econometría financiera avanzada

| # | Notebook | Temas |
|---|---|---|
| 14 | [Volatilidad: ARCH, GARCH y EGARCH](notebooks/14_volatilidad_arch_garch.ipynb) | Efectos ARCH, GARCH(1,1), distribución t, apalancamiento (GJR, EGARCH), pronóstico de volatilidad, VaR y prueba de Kupiec, volatilidad realizada |
| 15 | [VAR y causalidad de Granger](notebooks/15_var_y_causalidad_granger.ipynb) | Vectores autorregresivos, selección de rezagos, causalidad de Granger, impulso-respuesta, descomposición de varianza |
| 16 | [Cointegración y VECM](notebooks/16_cointegracion_y_vecm.ipynb) | Regresión espuria, Engle-Granger, modelo de corrección de errores, Johansen, VECM, *pairs trading* |

El Módulo IV completa las unidades 3 y 4 del [temario oficial](#temario-oficial-y-dónde-se-ve-cada-tema): predicción de volatilidades y cointegración.

### Prácticas y lecturas

- [Prácticas](practicas/README.md): regresión múltiple, ARIMA, KNN, PCA y clustering, volatilidad y cointegración, y un proyecto integrador con datos del INEGI.
- [Lectura: instrumentos financieros y mercado de capitales](lecturas/instrumentos_financieros.md).
- Cada notebook termina con **referencias**: la bibliografía del programa oficial (marcada como *[temario]*) y los artículos originales de cada método.

## Laboratorio interactivo

El laboratorio es una aplicación web en Streamlit con una página por tema. Cada página incluye un resumen de la teoría, controles para experimentar, **preguntas guía** y ligas a su notebook y a su práctica.

| Módulo | Páginas |
|---|---|
| I · Fundamentos | Rendimientos y volatilidad · Regresión y beta · Portafolio de Markowitz |
| II · Series de tiempo | Procesos y estacionariedad (simulador) · Holt-Winters · ARIMA |
| III · Aprendizaje automático | KNN con frontera de decisión · PCA y clustering · Ridge y LASSO |
| IV · Econometría avanzada | GARCH y VaR · VAR y Granger · Cointegración (simulador de regresión espuria) |

**Uso sugerido:** leer la teoría en el notebook → experimentar en el laboratorio respondiendo las preguntas guía → formalizar en la práctica. La [guía de estudio](GUIA_DE_ESTUDIO.md) indica qué página corresponde a cada semana.

El laboratorio se instala y se usa **en tu propia computadora**: no necesita cuentas ni servidores, y después de la primera instalación funciona sin internet. Ver la sección siguiente.

## Instalación en tu computadora (3 pasos)

No necesitas saber programar ni usar la terminal.

1. **Instala Python** (3.10 o más reciente; se recomienda 3.12) desde <https://www.python.org/downloads/>.
   En Windows, durante la instalación **marca la casilla "Add python.exe to PATH"**.
2. **Descarga el curso:** baja el archivo **Source code (zip)** de la [última versión](https://github.com/nachovazquez98/curso-econometria-financiera-mx/releases/latest) (o el botón verde **Code → Download ZIP** para la versión más reciente en desarrollo) y descomprímelo en una carpeta. Si usas git: `git clone https://github.com/nachovazquez98/curso-econometria-financiera-mx.git`.
3. **Haz doble clic** en el archivo de tu sistema:

| Sistema | Laboratorio interactivo | Notebooks (JupyterLab) |
|---|---|---|
| Windows | `iniciar_laboratorio.bat` | `iniciar_notebooks.bat` |
| macOS | `iniciar_laboratorio.command` | `iniciar_notebooks.command` |
| Linux | `iniciar_laboratorio.sh` | `iniciar_notebooks.sh` |

La **primera vez** se crea un entorno aislado en la carpeta `.venv` y se instalan las librerías (necesita internet y tarda unos minutos). Después se abre directamente en tu navegador, también **sin internet**. Para cerrar, cierra la ventana negra (la terminal) que se abrió.

**Si algo falla:**

- *Windows dice que no encuentra Python:* reinstálalo marcando "Add python.exe to PATH".
- *macOS no deja abrir el archivo* ("desarrollador no identificado"): clic derecho sobre el archivo → **Abrir** → **Abrir**. Si dice que no tiene permisos, abre la Terminal en la carpeta y escribe `bash iniciar_laboratorio.sh`.
- *Linux:* desde una terminal en la carpeta, ejecuta `bash iniciar_laboratorio.sh`. En Ubuntu o Debian puede hacer falta `sudo apt install python3-venv`.
- *La instalación quedó a medias:* borra la carpeta `.venv` y vuelve a hacer doble clic.
- *Para desinstalar:* borra la carpeta del curso. No se instala nada fuera de ella.

### Google Colab (sin instalar nada)

Abre cualquier notebook con el botón **Abrir en Colab** que aparece al inicio. La primera celda clona este repositorio para tener los datos y las utilidades, e instala `arch` en los notebooks que lo necesitan. El laboratorio interactivo no está disponible en Colab.

### Instalación manual (usuarios con experiencia)

```bash
git clone https://github.com/nachovazquez98/curso-econometria-financiera-mx.git
cd curso-econometria-financiera-mx
python -m venv .venv
source .venv/bin/activate        # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab                      # notebooks
streamlit run laboratorio/app.py # laboratorio
```

### Sin internet

Los datos de Banxico, INEGI y CNBV vienen incluidos en `datos/`. Para los precios de Yahoo Finance y las noticias de Hugging Face:

- Si una descarga falla, se usan automáticamente **datos sintéticos** y se avisa en pantalla.
- Para forzar este modo (por ejemplo en un salón sin red), define la variable de entorno `ECONFIN_SIN_CONEXION=1`, o activa el interruptor de la barra lateral del laboratorio.

Los datos sintéticos (`sinteticos.py`) imitan los hechos estilizados de los mercados: clusters de volatilidad GARCH, colas pesadas, correlación entre emisoras con factores de mercado y sector, un episodio de estrés en 2020 y un ETF cointegrado con su índice. El código funciona igual, pero los números no coinciden con los comentarios de los notebooks, que se escribieron con datos reales.

### Token de Banxico (opcional)

Para descargar series actualizadas del [SIE de Banxico](https://www.banxico.org.mx/SieInternet/) se necesita un **token personal gratuito**: <https://www.banxico.org.mx/SieAPIRest/service/v1/token>.

**Nunca escribas el token dentro de un notebook.** Guárdalo como variable de entorno:

```bash
# Linux / macOS
export BANXICO_TOKEN="tu_token"
# Windows (PowerShell)
$env:BANXICO_TOKEN="tu_token"
```

En Google Colab, guárdalo en el panel **Secrets** (ícono de llave) con el nombre `BANXICO_TOKEN` y ejecuta:

```python
import os
from google.colab import userdata
os.environ["BANXICO_TOKEN"] = userdata.get("BANXICO_TOKEN")
```

Sin token todo funciona igual con la copia de `datos/banxico_mensual.csv`.

## Estructura

```
curso-econometria-financiera-mx/
├── GUIA_DE_ESTUDIO.md  ruta de aprendizaje, plan de 16 semanas y autoevaluación
├── notebooks/      17 notebooks en cuatro módulos (material académico)
├── laboratorio/    aplicación Streamlit: app.py, comun.py y una página por tema
├── practicas/      enunciados de las prácticas y del proyecto integrador
├── lecturas/       material de lectura complementario
├── datos/          datos abiertos (ver datos/FUENTES.md)
│   └── proyecto/   series del INEGI y DataMéxico para el proyecto integrador
├── scripts/        instalador usado por los lanzadores iniciar_*
├── iniciar_*       lanzadores de doble clic (Windows .bat, macOS .command, Linux .sh)
├── utilidades.py   leer datos y descargar de Yahoo, Banxico y Hugging Face
├── sinteticos.py   datos simulados para trabajar sin conexión
└── requirements.txt
```

`utilidades.py` es intencionalmente pequeño: todo el análisis se escribe dentro de los notebooks para que se pueda leer paso a paso.

## Notas

- Los precios se descargan de Yahoo Finance al ejecutar cada notebook, con fechas fijas para que los resultados sean reproducibles. Yahoo a veces limita las descargas: si pasa, se usarán datos sintéticos; espera unos minutos y vuelve a ejecutar.
- Las fechas de los ejemplos terminan entre 2024 y principios de 2025. Puedes cambiarlas para trabajar con datos más recientes.

## Contribuir

Las correcciones y mejoras son bienvenidas: abre un *issue* o un *pull request*. Si usas este material en una clase, se agradece que lo cites.

## Licencia

Código bajo licencia **MIT** y contenido bajo **CC BY 4.0**. Ver [LICENSE](LICENSE) y [CREDITOS.md](CREDITOS.md).
