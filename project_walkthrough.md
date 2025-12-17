# Resumen del Proyecto: Predicción de Retención de Clientes (Churn)

Este proyecto implementa una solución completa de Machine Learning para predecir si un cliente de una empresa de telecomunicaciones se dará de baja (Churn).

El flujo de trabajo abarca desde el análisis de datos hasta el despliegue de una API REST funcional.

## Estructura y Roles de los Archivos

A continuación se describen los componentes fundamentales del proyecto y su función:

### 1. Datos y Exploración

- **`datasets/WA_Fn-UseC_-Telco-Customer-Churn.csv`**: El conjunto de datos original. Contiene información demográfica y de servicios de los clientes, incluyendo la variable objetivo `Churn` (si se fue o no).
- **`notebooks/CasPractic.ipynb`**: Es el "laboratorio" del proyecto. Aquí se realizó:
  - La carga y limpieza de datos (tratar nulos, normalizar nombres).
  - El Análisis Exploratorio de Datos (EDA) para entender correlaciones.
  - El entrenamiento y validación inicial del modelo de Regresión Logística.

### 2. Entrenamiento y Persistencia

- **`notebooks/CasPractic.ipynb`**: Es el "laboratorio" y **fábrica** del modelo.
  - Realiza la carga, limpieza y análisis de datos.
  - Entrena el modelo final y lo **serializa** (guarda) en `models/churn-model.pck`.
- **`models/churn-model.pck`**: Es el **artefacto binario** resultante. Contiene el `DictVectorizer` y el modelo entrenado (`LogisticRegression`).

### 3. Lógica de Predicción y API

- **`churn_predict_service.py`**: Contiene la **lógica de negocio** pura.
  - Define la función `predict_single(customer, dv, model)`.
  - Se encarga de transformar los datos del cliente y devolver la probabilidad de baja.
  - Está desacoplado de la web, por lo que podría usarse en cualquier otro contexto.
- **`churn_predict_app.py`**: Es la interfaz web (**API REST**) construida con **Flask**.
  - Carga el modelo `churn-model.pck` al iniciarse.
  - Expone el endpoint `POST /predict`.
  - Recibe JSON, llama a la lógica de `churn_predict_service.py` y devuelve la respuesta en formato JSON.

### 4. Verificación

- **`test_server.py`**: Un script cliente para comprobar que la API funciona.
  - Envía una petición HTTP POST con datos de un cliente ficticio a `http://localhost:8000/predict`.
  - Imprime la respuesta del servidor (probabilidad de churn), simulando lo que haría una aplicación real consumiendo nuestro servicio.

---

## Flujo de Ejecución Resumido

1.  **Entrenar**: Ejecutar las celdas finales de `notebooks/CasPractic.ipynb` -> Genera `models/churn-model.pck`.
2.  **Servir**: Ejecutar `churn_predict_app.py` -> Inicia el servidor web escuchando en el puerto 8000.
3.  **Consumir**: Ejecutar todas las celdas de `/notebooks/client.ipynb` -> Envía datos al servidor y recibe la predicción.
