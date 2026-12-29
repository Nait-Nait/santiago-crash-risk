# Modelo de siniestralidad vial en Santiago

Modelo que estima qué calles de Santiago se parecen más a los lugares donde se han registrado siniestros de tránsito. Usa los datos de CONASET de 2020 a 2024 y la red vial de Overture Maps. El trabajo está organizado con el framework OSEMN.

![Mapa de Santiago con el puntaje de riesgo por calle](reports/figures/risk-map.png)

## Resultados

Medidos en zonas de la ciudad que los modelos no vieron al entrenar:

| Modelo | AUC | Recall | Especificidad |
|---|---|---|---|
| Regresión logística | 0,63 | 0,88 | 0,33 |
| XGBoost | 0,74 | 0,55 | 0,81 |

XGBoost separa mejor los siniestros de los puntos de control, pero con el umbral elegido no detecta el 45 % de los siniestros. Ambos modelos usan solo la ubicación.

## Framework de trabajo: OSEMN

[OSEMN](https://www.datascience-pm.com/osemn/) divide un proyecto de ciencia de datos en cinco fases. Cada notebook corresponde a una.

| Fase | Notebook | Qué se hace |
|---|---|---|
| Obtención (*Obtain*) | [`01-obtain`](notebooks/01-obtain.ipynb) | Descarga de 367.235 siniestros desde la API de CONASET y de la red vial con DuckDB |
| Limpieza (*Scrub*) | [`02-scrub`](notebooks/02-scrub.ipynb) | Limpieza, puntos de control con BallTree y hexágonos H3 |
| Exploración (*Explore*) | [`03-explore`](notebooks/03-explore.ipynb) | Horarios y distribución espacial de los siniestros |
| Modelado (*Model*) | [`04-model`](notebooks/04-model.ipynb) | Regresión logística y XGBoost, con validación por zonas |
| Interpretación (*iNterpret*) | [`05-interpret`](notebooks/05-interpret.ipynb) | Curva ROC, matriz de confusión, importancia de variables y mapa |

La descarga y las métricas están en [`src`](src), y los gráficos en [`reports/figures`](reports/figures). El código y los notebooks están en inglés.

## Método

CONASET registra dónde hubo siniestros, pero un clasificador también necesita lugares donde no los hubo. Para eso generé puntos al azar sobre las vías principales y descarté los que estaban a menos de 100 metros de un siniestro. Cada punto se asigna a un hexágono H3, que sirve para dividir la ciudad en zonas.

Quedaron 92.052 siniestros y 46.328 puntos de control. Con esos datos comparé una regresión logística y XGBoost.

### Validación por zonas

Los puntos cercanos se parecen mucho entre sí. Al dividir los datos al azar, el modelo se evalúa con vecinos de lo que ya vio y el resultado parece mejor de lo que es. Por eso separé zonas completas de la ciudad para la prueba. En la validación, el AUC de XGBoost baja de 0,80 al dividir al azar a 0,69 al dividir por zonas.

### Versión con Waze

La primera versión del proyecto cruzaba además los siniestros con reportes de tráfico de Waze, usando los hexágonos H3 para unir coordenadas que nunca coinciden exactamente. Con los datos divididos al azar, XGBoost llegó a un AUC de 0,88 y la regresión logística a 0,76.

Ya no tengo el archivo de Waze, así que no pude repetir esa prueba separando por zonas. Los resultados de arriba usan solo datos que cualquiera puede descargar.

## Cómo ejecutarlo

Requiere Python 3.12 y conexión a internet.

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/jupyter nbconvert --to notebook --execute --inplace notebooks/*.ipynb
```

Los notebooks van en orden, porque cada uno usa los archivos que deja el anterior.

## Limitaciones

- Que una calle no tenga siniestros registrados no significa que sea segura.
- Los puntos de control están solo en vías principales, mientras que los siniestros pueden estar en cualquier calle.
- El puntaje sirve para comparar calles, pero no se puede leer como una probabilidad.
- Faltan datos de tráfico y de clima.

## Datos y créditos

Las fuentes y licencias están en [`data/README.md`](data/README.md).

## Autor

Bastián Ortiz de Zárate Vergara
