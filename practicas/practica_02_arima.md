# Práctica 2 · Modelos ARIMA para un activo financiero

**Notebooks de apoyo:** [01](../notebooks/01_rendimientos_y_volatilidad.ipynb), [07](../notebooks/07_maxima_verosimilitud_aic_bic.ipynb) y [08](../notebooks/08_estacionariedad_y_arima.ipynb)

## Planteamiento

Una casa de bolsa te pide un pronóstico sobre una emisora o ETF de tu elección. Descarga sus precios diarios de Yahoo Finance con al menos diez años de historia (si cotiza desde hace menos tiempo, usa su máximo histórico). Reserva el último día disponible para comparar tu pronóstico con el dato real.

## Primera parte · Descripción de la serie

1. Describe brevemente la emisora o ETF: a qué se dedica o qué replica.
2. Grafica el precio de cierre. Describe su tendencia y a qué crees que se debe.
3. Grafica los rendimientos. Señala dónde se concentra la volatilidad (*clusters*) y relaciona al menos un cluster con un evento macroeconómico o con una noticia o reporte de la emisora.

## Segunda parte · Modelo ARIMA

1. Presenta los histogramas de la serie en niveles y en rendimientos y descríbelos.
2. Aplica las pruebas de raíz unitaria **Dickey-Fuller Aumentada**, **Phillips-Perron** y **KPSS** a la serie en niveles y en rendimientos. Interprétalas.
3. Presenta los correlogramas (ACF y PACF) e interprétalos.
4. Estima **al menos dos** especificaciones ARIMA que garanticen la estacionariedad. Una de ellas puede elegirse automáticamente por criterios de información (auto-ARIMA).
5. Presenta una tabla con, para cada modelo: valor p de la prueba de Ljung-Box, AIC, dato real, dato pronosticado y diferencia. Explica los resultados.
6. Con el **mejor modelo**, analiza los residuales y verifica si cumplen los supuestos de:
   - homocedasticidad,
   - no autocorrelación,
   - normalidad.
7. Compara tu pronóstico con el dato real y con el de una caminata aleatoria ("mañana igual que hoy"). ¿Tu modelo es mejor? Argumenta.

## Entregable

Un notebook ejecutado con todo el análisis y, opcionalmente, un video corto (3 minutos como máximo) en el que expliques tus resultados y gráficos principales. Cita las fuentes que consultes.
