# Fuentes de databricks-ml-analysis

Consultadas el 2026-12-10 abriendo cada página con WebFetch (copias almacenadas por la herramienta; la hora de captura figura en cada resultado, entre 09:26 y 16:47 UTC). Una página de resumen no equivale a leer el manual completo: confirma los detalles en la fuente antes de citar.

| Fuente | Respalda |
|---|---|
| [Manage models in Unity Catalog](https://docs.databricks.com/machine-learning/manage-model-lifecycle/index.md) | Nombre de tres niveles, versiones, alias, privilegios (`EXECUTE`, `CREATE MODEL VERSION`), linaje con `mlflow.log_input` (MLflow 2.11.0+), tags, promoción por copia de versión, ausencia de stages. |
| [MLflow on Databricks](https://docs.databricks.com/mlflow/index.md) | Seguimiento de experimentos, comparación de runs, Logged Model, integración del registro con Unity Catalog. |
| [Hyperparameter tuning](https://docs.databricks.com/machine-learning/automl-hyperparam-tuning/index.md) | Optuna y Ray Tune recomendados; Hyperopt obsoleto y ausente de Runtime ML después de 16.4 LTS ML. |
| [Model Serving](https://docs.databricks.com/machine-learning/model-serving/index.md) | Endpoints REST serverless para modelos personalizados; enlaces a monitoreo, solución de problemas, límites y pruebas de carga. |
| [Data quality monitoring](https://docs.databricks.com/data-governance/unity-catalog/data-quality-monitoring/index.md) | Detección de anomalías (frescura, completitud) y perfilado; el perfilado puede vigilar tablas de inferencia. |
| [Data lineage](https://docs.databricks.com/data-governance/unity-catalog/data-lineage.md) | Qué captura el linaje, requisitos, retención (395 días en tablas de sistema; sin datos previos al 2024-09-01), límites y consulta con `system.access.table_lineage`. |
| [System tables](https://docs.databricks.com/admin/system-tables/index.md) | Tablas por esquema con retención, requisitos de acceso (`USE CATALOG`, `USE SCHEMA`, `SELECT`). |
| [Índice llms.txt](https://docs.databricks.com/llms.txt) | Existencia de las demás páginas de ML, MLflow, serving, gobierno y administración. |

## Material de apoyo no abierto como página web

Las skills de Databricks cargadas en la sesión (`databricks-core`, `databricks-ml-training`, `databricks-model-serving`, `databricks-mlflow-evaluation`, `databricks-docs`) respaldan la regla de nunca elegir perfil automáticamente, el uso de `--profile`, los alias `@prod`/`@challenger`, el doble chequeo `state.ready` y `state.config_update` y el cambio de versión en dos pasos. Son guías de herramienta, no documentación primaria; contrástalas con la documentación oficial si algo es crítico.

## No verificado en esta revisión

- Ningún comando se ejecutó contra un workspace: la CLI de Databricks no estaba instalada y no había perfil.
- No se abrió la página «Monitor endpoints», así que no se afirma qué métricas ni logs expone.
- El índice de Model Serving no menciona inference tables; no se afirma que existan ni que no.
- No se verificaron nombres de columnas de `system.serving.*`, `system.billing.usage` ni `system.mlflow.*`; se deben descubrir con `DESCRIBE`.
- La página de data quality monitoring no nombra tipos de perfil ni métricas de deriva; no se afirmó ninguno.
- La documentación consultada no describe cómo comparar versiones de un modelo; el método de comparación del procedimiento es práctica propuesta.
- La sintaxis exacta de `databricks registered-models list` no se verificó.
