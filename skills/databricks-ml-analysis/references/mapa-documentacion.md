# Mapa de documentación oficial de Databricks para ML

Páginas abiertas el 2026-12-10 (ver `fuentes.md`). Ábrelas de nuevo antes de citar detalles: la documentación cambia. Las URL `/aws/en/...` son las que enlazan las propias páginas; confirma la variante de tu nube.

| Necesidad | Página | Qué se verificó |
|---|---|---|
| Ciclo de vida de modelos en UC | https://docs.databricks.com/machine-learning/manage-model-lifecycle/index.md | Registro con nombre de tres niveles, versiones, alias, permisos, linaje, tags, promoción, sin stages. No describe comparación de versiones. |
| Tracking y runs | https://docs.databricks.com/mlflow/index.md | Remite a Experiment tracking y Logged Model; el índice no describe autologging. |
| Ajuste de hiperparámetros | https://docs.databricks.com/machine-learning/automl-hyperparam-tuning/index.md | Optuna y Ray Tune recomendados; Hyperopt obsoleto. |
| Serving | https://docs.databricks.com/machine-learning/model-serving/index.md | Endpoints REST serverless; enlaza Monitor endpoints, Troubleshoot, Limits y Load test. No menciona inference tables. |
| Monitoreo de endpoints | https://docs.databricks.com/aws/en/machine-learning/model-serving/monitor-diagnose-endpoints.md | Solo se confirmó que existe (enlace de la página anterior); no se abrió. |
| Calidad de datos y perfiles | https://docs.databricks.com/data-governance/unity-catalog/data-quality-monitoring/index.md | Detección de anomalías (frescura, completitud) y perfilado, que puede vigilar tablas de inferencia; no define tipos de perfil ni métricas de deriva. |
| Linaje | https://docs.databricks.com/data-governance/unity-catalog/data-lineage.md | Qué captura, requisitos, retención y límites. |
| System tables | https://docs.databricks.com/admin/system-tables/index.md | Lista de tablas con retención (billing, access lineage, serving, mlflow, lakeflow). |
| Índice completo | https://docs.databricks.com/llms.txt | Índice de toda la documentación; úsalo para páginas que aquí no figuran. |

## Skills de Databricks a las que enrutar

| Tarea | Skill |
|---|---|
| CLI, perfiles, autenticación | `databricks-core` |
| Entrenar, registrar, scoring batch, Feature Engineering | `databricks-ml-training` |
| Endpoints, tráfico, logs, métricas, cambio de versión | `databricks-model-serving` |
| Permisos, linaje y system tables con SQL | `databricks-unity-catalog` |
| Evaluación de agentes y apps GenAI | `databricks-mlflow-evaluation` |
| Jobs de reentrenamiento | `databricks-jobs`, `databricks-serverless` |
| Cualquier tema no cubierto | `databricks-docs` |
