# Práctica 1 · Regresión lineal múltiple con datos financieros

**Notebooks de apoyo:** [00](../notebooks/00_python_y_datos_financieros.ipynb) y [02](../notebooks/02_regresion_lineal.ipynb)

## Planteamiento

Construye un modelo de regresión lineal múltiple que combine **activos de la Bolsa Mexicana de Valores** (descargados de Yahoo Finance) con **al menos una variable macroeconómica** del SIE de Banxico. Usa como mínimo tres años de información mensual.

## Actividades

1. **Contexto.** Explica cuál es tu variable dependiente, cuáles son las independientes y por qué esperas que estén relacionadas.
2. **Calidad de datos.** Revisa si hay datos nulos o faltantes y explica cómo los resolviste.
3. **Análisis exploratorio (EDA).**
   - Grafica en conjunto la evolución de los activos financieros (por ejemplo en base 100).
   - Grafica por separado las variables macroeconómicas. Si usas un índice (INPC, IGAE), transfórmalo a variación porcentual.
   - Presenta la estadística descriptiva y comenta lo más relevante.
   - Incluye histogramas y boxplots e interprétalos.
   - Presenta la matriz de correlación e interprétala.
4. **Multicolinealidad.** Calcula el Factor de Inflación de Varianza (VIF). Si hay problemas, corrígelos y demuestra que el modelo corregido ya no los tiene.
5. **Entrenamiento y prueba.** Divide la muestra en 70% entrenamiento y 30% prueba **en orden cronológico**.
6. **Estimación e interpretación.**
   - Interpreta cada coeficiente (beta) junto con su nivel de significancia.
   - Interpreta la $R^2$, la $R^2$ ajustada y el estadístico $F$.
   - Determina si el modelo tiene sobreajuste o subajuste.
   - Compara el RMSE de al menos dos modelos distintos e interpreta la diferencia.
7. **Pronóstico.** Pronostica tu variable dependiente para el mes siguiente al último dato disponible. Explica qué valores supusiste para las variables independientes.
8. **Conclusión.** Resume en un párrafo lo que aprendiste del análisis y sus limitaciones (por ejemplo, el riesgo de regresión espuria con variables en niveles).

## Entregable

Un notebook ejecutado de principio a fin, con el código, los resultados y la interpretación de cada sección.
