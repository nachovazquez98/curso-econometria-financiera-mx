# Práctica 3 · Clasificación con K vecinos más cercanos (KNN)

**Notebook de apoyo:** [09](../notebooks/09_knn.ipynb)

## Planteamiento

Busca en [Hugging Face Datasets](https://huggingface.co/datasets) (o en otra fuente abierta) un conjunto de datos de **clasificación binaria**, de preferencia con aplicación financiera o económica (riesgo de crédito, fraude, abandono de clientes, etc.). Revisa su licencia y cítalo.

## Actividades

1. **Análisis exploratorio.** Describe el dataset, sus variables y la proporción de cada clase. Incluye gráficos y comenta los hallazgos.
2. **Escalado.** Estandariza las variables con la normalización min-max y con al menos **dos técnicas adicionales** (por ejemplo `StandardScaler` y `RobustScaler`). Compara su efecto en el desempeño del modelo.
3. **Modelo KNN.** Implementa el clasificador y elige sus hiperparámetros con validación cruzada.
4. **Evaluación.** Reporta precisión, sensibilidad (*recall*), F1 y exactitud (*accuracy*), junto con la matriz de confusión.
5. **Desbalance.** Aplica una técnica de sobremuestreo como **SMOTE** (solo sobre el conjunto de entrenamiento) y compara las métricas con y sin ella.
6. **Curva ROC.** Grafica la curva ROC y calcula el AUC.
7. **Interpretación.** Explica qué tan útil sería el modelo en la práctica. ¿Qué tipo de error (falso positivo o falso negativo) es más costoso en tu problema y cómo afecta eso a la elección del modelo?

## Entregable

Un notebook ejecutado con el código, los resultados y la interpretación de cada sección.
