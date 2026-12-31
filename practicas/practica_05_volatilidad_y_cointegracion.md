# Práctica 5 · Volatilidad condicional, VaR y cointegración

**Notebooks de apoyo:** [14](../notebooks/14_volatilidad_arch_garch.ipynb), [15](../notebooks/15_var_y_causalidad_granger.ipynb) y [16](../notebooks/16_cointegracion_y_vecm.ipynb)

> Práctica propuesta para cubrir los temas 3 y 4 del programa oficial (predicción de volatilidades y cointegración). No forma parte de las prácticas originales del curso.

## Parte A · Volatilidad y Valor en Riesgo

Elige una emisora, un ETF o un tipo de cambio con al menos diez años de datos diarios.

1. Presenta evidencia de **efectos ARCH**: gráficos de los rendimientos al cuadrado, ACF de los cuadrados y prueba ARCH-LM.
2. Estima al menos **tres** modelos de volatilidad (por ejemplo GARCH, GJR-GARCH y EGARCH) con distribución normal y t. Presenta una tabla con los parámetros, la log-verosimilitud, el AIC y el BIC.
3. Para el mejor modelo, interpreta la **persistencia**, la volatilidad de largo plazo, la vida media de un choque y, si aplica, el **efecto apalancamiento**.
4. Verifica que los residuales estandarizados ya no tengan efectos ARCH.
5. Calcula el **VaR al 99% y al 95%** a un día y valídalo fuera de muestra (al menos dos años) con la prueba de **Kupiec**. Compáralo con un VaR histórico.

## Parte B · Interacciones entre mercados

1. Estima un **VAR** con los rendimientos de tu activo y de al menos otras dos variables relevantes (un índice extranjero, el tipo de cambio, una tasa de interés). Justifica el número de rezagos.
2. Presenta las pruebas de **causalidad de Granger** y discute qué significan (y qué no).
3. Presenta y explica las funciones **impulso-respuesta** y la **descomposición de varianza**. Justifica el orden de Cholesky.

## Parte C · Cointegración

1. Propón un par (o un grupo) de series con razones económicas para estar cointegradas (ETF e índice, acciones del mismo sector, la misma empresa en dos bolsas, *spot* y futuro).
2. Verifica que sean $I(1)$ y prueba la cointegración con **Engle-Granger** y con **Johansen**.
3. Si hay cointegración, estima el **ECM** o el **VECM** e interpreta la velocidad de ajuste.
4. Discute si las desviaciones del equilibrio podrían aprovecharse con una estrategia de pares y por qué podría no ser rentable en la práctica.

## Entregable

Un notebook ejecutado con el código, los resultados y la interpretación de cada sección. Puedes usar el [laboratorio interactivo](../README.md#laboratorio-interactivo) para explorar antes de formalizar el análisis.
