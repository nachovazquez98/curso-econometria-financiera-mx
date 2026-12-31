# Práctica 4 · PCA, regresión por componentes y clustering de emisoras

**Notebooks de apoyo:** [10](../notebooks/10_pca.ipynb) y [11](../notebooks/11_kmeans_y_texto.ipynb)

## Planteamiento

Trabaja con las emisoras que integran el IPC de la BMV en un periodo de al menos un año y medio.

## Actividades

1. **Datos.** Descarga los precios, elimina las emisoras con demasiados datos faltantes y calcula rendimientos. Explica qué emisoras eliminaste y por qué.
2. **Redundancia.** Identifica los pares de emisoras con correlación muy alta (por ejemplo, mayor a 0.9) y decide si conviene conservar ambas.
3. **PCA.**
   - Estandariza los rendimientos y estima los componentes principales.
   - Presenta el gráfico de varianza explicada y decide cuántos componentes conservar (por ejemplo, para llegar a 90% o 95% de la varianza).
   - Interpreta los dos primeros componentes a partir de sus cargas.
4. **Regresión por componentes (PCR).** Elige una emisora como variable dependiente y explícala con los componentes principales del resto. Divide la muestra en entrenamiento y prueba en orden cronológico y reporta $R^2$, RMSE y MAPE. Compara con una regresión que use directamente las emisoras.
5. **Pronóstico (opcional).** Pronostica la emisora elegida con un modelo de series de tiempo (por ejemplo Holt-Winters, notebook 06) y compáralo con la PCR.
6. **Clustering.**
   - Describe cada emisora con al menos dos características (rendimiento y volatilidad anualizados, beta, etc.).
   - Agrúpalas con K-means; elige $K$ con el método del codo y la silueta.
   - Compara con un clustering jerárquico (dendrograma).
   - Interpreta los grupos: ¿qué tienen en común las emisoras de cada uno? ¿Cómo usarías los grupos para diversificar un portafolio?

## Entregable

Un notebook ejecutado con el código, los resultados y la interpretación de cada sección.
