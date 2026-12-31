# Proyecto integrador · Análisis y pronóstico de un indicador económico de México

**Notebooks de apoyo:** [04](../notebooks/04_exploracion_series_de_tiempo.ipynb) a [08](../notebooks/08_estacionariedad_y_arima.ipynb)

## Planteamiento

En la carpeta [`datos/proyecto/`](../datos/proyecto/) hay series económicas de México descargadas del INEGI y de DataMéxico: remesas, inversión extranjera directa, PIB trimestral, personal ocupado y remuneraciones en manufactura, confianza empresarial, productividad laboral, inflación, entre otras. La descripción de cada archivo y cómo leerlo están en [`datos/FUENTES.md`](../datos/FUENTES.md).

Elige **una serie** (o descarga otra de una fuente oficial) y realiza un análisis completo de series de tiempo.

## Actividades

1. **Contexto.** Explica qué mide la serie, su fuente, su frecuencia y por qué es relevante para el sistema financiero o para la economía mexicana.
2. **Preparación.** Lee el archivo, construye el índice de fechas con su frecuencia y documenta cualquier limpieza (datos faltantes, cambios de base, saltos abruptos).
3. **Exploración.** Grafica la serie con anotaciones de eventos relevantes, calcula tasas de crecimiento y analiza la ACF y la PACF.
4. **Descomposición.** Separa tendencia, estacionalidad y residuo. Justifica si el modelo es aditivo o multiplicativo.
5. **Estacionariedad.** Aplica las pruebas ADF, PP y KPSS y determina el orden de integración.
6. **Modelado.** Estima al menos tres modelos: un pronóstico ingenuo (estacional si aplica), Holt-Winters y un ARIMA o SARIMA.
7. **Evaluación.** Compara los modelos fuera de muestra (MAE, RMSE, MAPE) usando validación que respete el orden temporal.
8. **Pronóstico.** Con el mejor modelo, pronostica los siguientes periodos e interpreta el resultado y su incertidumbre.
9. **Conclusiones.** Resume los hallazgos, las limitaciones del análisis y qué harías para mejorarlo.

## Entregable

Un notebook ejecutado y un resumen ejecutivo de una cuartilla con los resultados principales.
