# Guía de estudio

Esta guía convierte el repositorio en un **curso autodidacta**: te dice por dónde empezar, en qué orden estudiar, cuándo practicar y cómo comprobar que aprendiste. Sigue el programa de la asignatura *Econometría Financiera* de la Especialidad en Administración de Riesgos Financieros (ESE-IPN).

## Antes de empezar

### ¿Para quién es?

Para estudiantes de economía, finanzas, actuaría o ingeniería, y para profesionales del sector financiero que quieran aprender econometría aplicada a riesgos con herramientas modernas.

### Conocimientos previos

| Tema | Qué necesitas saber | Dónde repasarlo |
|---|---|---|
| Estadística | Media, varianza, correlación, distribución normal, prueba de hipótesis, valor p | [Khan Academy: estadística y probabilidad](https://es.khanacademy.org/math/statistics-probability) |
| Álgebra lineal | Vectores, matrices, producto de matrices (para portafolios, PCA y VAR) | [Khan Academy: álgebra lineal](https://es.khanacademy.org/math/linear-algebra) |
| Python | Variables, listas, funciones y ciclos. El notebook 00 enseña lo demás | [Tutorial oficial de Python en español](https://docs.python.org/es/3/tutorial/) |
| Finanzas | Qué es una acción, un índice, un bono y un rendimiento | [Lectura: instrumentos financieros](lecturas/instrumentos_financieros.md) |

No necesitas ser experto en ninguno: cada notebook explica la intuición antes de las fórmulas.

### Cómo instalarlo

Sigue los [3 pasos de instalación](README.md#instalación-en-tu-computadora-3-pasos) del README. Si prefieres no instalar nada, abre los notebooks en Google Colab con el botón que tiene cada uno.

## El método de estudio: leer → experimentar → practicar

Para cada tema:

1. **Lee el notebook** con calma y ejecuta cada celda. Antes de ejecutar, intenta adivinar qué va a salir.
2. **Experimenta en el laboratorio** (`iniciar_laboratorio`). Mueve los controles y responde las *preguntas guía* de la página.
3. **Haz los ejercicios** del final del notebook en una copia propia.
4. Al terminar el módulo, **resuelve la práctica** y la **autoevaluación** de esta guía.

## Plan de 16 semanas

El programa oficial asigna **6 horas por semana**. Las horas por notebook son orientativas.

| Semana | Estudia | Laboratorio | Horas | Práctica |
|---|---|---|---|---|
| **Módulo I · Fundamentos** | | | | |
| 1 | [00 · Python y datos financieros](notebooks/00_python_y_datos_financieros.ipynb) + [lectura de instrumentos](lecturas/instrumentos_financieros.md) | — | 6 | |
| 2 | [01 · Rendimientos y volatilidad](notebooks/01_rendimientos_y_volatilidad.ipynb) | Rendimientos y volatilidad | 5 | |
| 3 | [02 · Regresión lineal](notebooks/02_regresion_lineal.ipynb) | Regresión y beta | 6 | [Práctica 1](practicas/practica_01_regresion_multiple.md) |
| 4 | [03 · Portafolios de Markowitz](notebooks/03_portafolio_markowitz.ipynb) | Portafolio de Markowitz | 5 | |
| **Módulo II · Series de tiempo** | | | | |
| 5 | [04 · Exploración y descomposición](notebooks/04_exploracion_series_de_tiempo.ipynb) + [05 · Interpolación](notebooks/05_interpolacion_y_extrapolacion.ipynb) | — | 6 | |
| 6 | [06 · Holt-Winters](notebooks/06_suavizamiento_exponencial_holt_winters.ipynb) | Holt-Winters | 5 | |
| 7 | [07 · Máxima verosimilitud, AIC y BIC](notebooks/07_maxima_verosimilitud_aic_bic.ipynb) | — | 5 | |
| 8 | [08 · Estacionariedad y ARIMA](notebooks/08_estacionariedad_y_arima.ipynb) | Procesos y estacionariedad · ARIMA | 6 | |
| 9 | Repaso del módulo II | ARIMA | 6 | [Práctica 2](practicas/practica_02_arima.md) |
| **Módulo III · Aprendizaje automático** | | | | |
| 10 | [09 · KNN](notebooks/09_knn.ipynb) | Clasificación con KNN | 5 | [Práctica 3](practicas/practica_03_knn.md) |
| 11 | [10 · PCA](notebooks/10_pca.ipynb) + [11 · K-means y texto](notebooks/11_kmeans_y_texto.ipynb) | PCA y clustering | 6 | [Práctica 4](practicas/practica_04_pca_y_clustering.md) |
| 12 | [12 · DBSCAN](notebooks/12_dbscan.ipynb) + [13 · Ridge y LASSO](notebooks/13_ridge_y_lasso.ipynb) | Ridge y LASSO | 6 | |
| **Módulo IV · Econometría financiera avanzada** | | | | |
| 13 | [14 · GARCH y VaR](notebooks/14_volatilidad_arch_garch.ipynb) | GARCH y VaR | 6 | |
| 14 | [15 · VAR y causalidad de Granger](notebooks/15_var_y_causalidad_granger.ipynb) | VAR y Granger | 5 | |
| 15 | [16 · Cointegración y VECM](notebooks/16_cointegracion_y_vecm.ipynb) | Cointegración | 6 | [Práctica 5](practicas/practica_05_volatilidad_y_cointegracion.md) |
| 16 | Proyecto final | — | 6 | [Proyecto integrador](practicas/proyecto_integrador.md) |

**¿Tienes menos tiempo?** La ruta corta del temario oficial son los notebooks 00, 01, 04, 06, 07, 08, 14, 15 y 16 (unas 9 semanas). Los notebooks 02, 03, 05 y 09 a 13 son temas complementarios que se vieron en clase.

## Autoevaluación por módulo

Al terminar cada módulo, intenta responder sin ver los notebooks. Despliega la respuesta solo después de intentarlo.

### Módulo I · Fundamentos

**Al terminar deberías poder:** descargar y preparar datos financieros; calcular e interpretar rendimientos y volatilidad; estimar e interpretar una regresión; construir la frontera eficiente de un portafolio.

<details><summary>1. ¿Por qué se trabaja con rendimientos y no con precios?</summary>

Porque los rendimientos son comparables entre activos y, a diferencia de los precios, fluctúan alrededor de una media estable (son aproximadamente estacionarios). Regresar precios con tendencia entre sí puede producir relaciones espurias.
</details>

<details><summary>2. ¿Qué ventaja tiene el rendimiento logarítmico sobre el simple?</summary>

Se suma en el tiempo: el rendimiento logarítmico de un periodo largo es la suma de los rendimientos logarítmicos de los subperiodos. El rendimiento simple, en cambio, se promedia con ponderaciones en un portafolio.
</details>

<details><summary>3. Una acción tiene beta de 0.6 respecto al IPC. ¿Qué significa?</summary>

Que, en promedio, cuando el IPC sube 1% la acción sube 0.6%: es una acción defensiva, menos sensible al mercado. La parte de su riesgo no explicada por el mercado (1 − R²) es riesgo idiosincrático, que se puede reducir diversificando.
</details>

<details><summary>4. ¿Por qué el riesgo de un portafolio puede ser menor que el promedio de los riesgos de sus activos?</summary>

Porque la varianza del portafolio, w'Σw, incluye las covarianzas. Si las correlaciones son menores a 1, los movimientos de unos activos compensan en parte los de otros: ese es el beneficio de diversificar.
</details>

### Módulo II · Series de tiempo

**Al terminar deberías poder:** describir y descomponer una serie; elegir y validar un modelo de suavizamiento exponencial; explicar la máxima verosimilitud y los criterios de información; aplicar la metodología Box-Jenkins de principio a fin.

<details><summary>1. ¿Qué hipótesis nula tienen las pruebas ADF y KPSS, y por qué conviene usarlas juntas?</summary>

ADF (y Phillips-Perron): H0 = la serie tiene raíz unitaria (no es estacionaria). KPSS: H0 = la serie es estacionaria. Como plantean hipótesis opuestas, la evidencia es más sólida cuando ADF rechaza y KPSS no rechaza.
</details>

<details><summary>2. ¿Cómo se usan la ACF y la PACF para proponer un modelo ARMA?</summary>

En un AR(p) la PACF se corta después del rezago p y la ACF decae gradualmente; en un MA(q) la ACF se corta después del rezago q y la PACF decae. En un ARMA ambas decaen, y conviene apoyarse en criterios de información.
</details>

<details><summary>3. ¿Por qué no se debe usar validación cruzada con datos mezclados al azar en series de tiempo?</summary>

Porque el modelo se entrenaría con observaciones posteriores a las que luego pronostica, es decir, con información del futuro. La validación debe respetar el orden temporal (por ejemplo, con TimeSeriesSplit).
</details>

<details><summary>4. ¿En qué se diferencian el AIC y el BIC?</summary>

Ambos premian el ajuste (−2 ln L) y castigan el número de parámetros, pero el BIC castiga más (k ln n contra 2k), así que tiende a elegir modelos más pequeños. Se elige el modelo con menor valor y solo se comparan modelos estimados con los mismos datos.
</details>

### Módulo III · Aprendizaje automático

**Al terminar deberías poder:** entrenar y evaluar un clasificador; elegir hiperparámetros con validación cruzada; reducir dimensión con PCA; agrupar observaciones; regularizar una regresión.

<details><summary>1. ¿Por qué hay que escalar las variables antes de usar KNN o K-means?</summary>

Porque ambos usan distancias. Sin escalar, la variable con mayor escala (por ejemplo, el ingreso en pesos) domina la distancia y las demás casi no influyen.
</details>

<details><summary>2. Con clases desbalanceadas, ¿por qué la exactitud puede engañar?</summary>

Porque un modelo que siempre predice la clase mayoritaria tiene una exactitud alta sin haber aprendido nada. Hay que revisar precisión, sensibilidad, F1 y AUC de la clase minoritaria.
</details>

<details><summary>3. ¿Qué representa el primer componente principal de los rendimientos de las emisoras del IPC?</summary>

Un factor de mercado: todas las emisoras tienen cargas del mismo signo, así que mide los movimientos comunes de la bolsa. Es el riesgo que no se puede diversificar dentro del mercado mexicano.
</details>

<details><summary>4. ¿Por qué LASSO puede llevar un coeficiente exactamente a cero y Ridge no?</summary>

La penalización L1 empuja con fuerza constante hacia cero sin importar el tamaño del coeficiente (umbral suave), mientras que la penalización L2 empuja proporcionalmente al coeficiente, así que lo encoge sin llegar a cero. Geométricamente, la región L1 es un rombo con esquinas sobre los ejes.
</details>

### Módulo IV · Econometría financiera avanzada

**Al terminar deberías poder:** detectar y modelar volatilidad condicional; calcular y validar un VaR; estimar un VAR e interpretar la causalidad de Granger; probar cointegración y estimar un modelo de corrección de errores.

<details><summary>1. En un GARCH(1,1), ¿qué significa que α + β = 0.97?</summary>

Que la volatilidad es muy persistente: un choque tarda en disiparse (la vida media es ln 0.5 / ln 0.97 ≈ 23 días). Mientras α + β sea menor que 1, la varianza regresa a su nivel de largo plazo ω / (1 − α − β).
</details>

<details><summary>2. ¿Qué es el efecto apalancamiento y qué modelos lo capturan?</summary>

Que las caídas del mercado aumentan la volatilidad más que las subidas del mismo tamaño. Lo capturan GJR-GARCH (con un término extra para choques negativos) y EGARCH (con un término asimétrico en el logaritmo de la varianza).
</details>

<details><summary>3. Si "X causa en el sentido de Granger a Y", ¿significa que X provoca Y?</summary>

No. Solo significa que el pasado de X mejora el pronóstico de Y. Puede deberse a una tercera variable omitida o a que un mercado incorpora la información antes que otro (por ejemplo, por diferencias de horario).
</details>

<details><summary>4. ¿Por qué NAFTRAC y el IPC están cointegrados con precios sin ajustar, pero no con precios ajustados?</summary>

El NAFTRAC replica al IPC y el arbitraje mantiene ambos precios unidos. El precio ajustado del ETF supone que los dividendos se reinvierten, mientras que el IPC es un índice de precios que no los incluye, así que con el tiempo se separan y la relación de equilibrio se rompe.
</details>

## Cómo saber si vas bien

- Puedes **explicar con tus palabras** la intuición de cada método antes de ver la fórmula.
- Puedes **reproducir** el análisis de un notebook con otro activo o con otra serie.
- Tus conclusiones **coinciden con lo que muestran los datos**, no con lo que esperabas encontrar.
- Sabes **qué no puede hacer** cada modelo (por ejemplo, que un ARIMA no captura la volatilidad o que KNN no extrapola).

## Para profundizar

Cada notebook termina con sus referencias. Como libros de cabecera:

- **Series de tiempo:** Enders, W. (2009). *Applied Econometric Time Series* (3.ª ed.). Bibliografía del programa oficial.
- **Pronósticos (gratis en línea):** Hyndman, R. J. y Athanasopoulos, G. (2021). [*Forecasting: Principles and Practice*](https://otexts.com/fpp3/).
- **Aprendizaje automático (gratis en línea):** James, G. et al. (2021). [*An Introduction to Statistical Learning*](https://www.statlearning.com).
- **Volatilidad:** Francq, C. y Zakoïan, J.-M. (2010). *GARCH Models*. Bibliografía del programa oficial.

La bibliografía completa está en [CREDITOS.md](CREDITOS.md).
