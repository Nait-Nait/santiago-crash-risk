# Datos

Los archivos no se incluyen en el repositorio. Se descargan al ejecutar el notebook 1.

| Archivo en `data/raw/` | Fuente | Cómo se obtiene |
|---|---|---|
| `conaset_crashes.csv` | [CONASET](https://www.conaset.cl), siniestros de tránsito 2020-2024 | API de ArcGIS, automático |
| `road_network.csv` | [Overture Maps](https://overturemaps.org), tema *transportation* | Consulta SQL con DuckDB, automático |

Overture elimina sus versiones después de unos 60 días, por lo que el notebook usa la vigente y la anota en `overture_release.txt`. Al repetir el proyecto más adelante, la cantidad de segmentos puede variar un poco.

Las columnas de CONASET vienen en español y se renombran en el notebook 2.

La red vial se publica bajo la licencia [ODbL](https://opendatacommons.org/licenses/odbl/). © OpenStreetMap contributors, Overture Maps Foundation.
