# Fuentes de data-engineer

Consultadas el 2026-12-10 abriendo cada página. La columna «Respalda» indica qué parte de la skill se apoya en ella. Una página de resumen no equivale a leer el estándar o el artículo completo: confirma los detalles en la fuente antes de citar cifras o numeración.

| Fuente | Respalda |
|---|---|
| [Delta Lake, Table deletes, updates, and merges](https://docs.delta.io/latest/delta-update.html) | Semántica de MERGE; error por múltiples coincidencias; idempotencia en foreachBatch; expresiones no determinísticas; evolución de esquema; versión mínima de cláusulas. |
| [Databricks, What is the medallion lakehouse architecture?](https://docs.databricks.com/aws/en/lakehouse/medallion) | Roles de bronze, silver y gold; calidad progresiva; el patrón es recomendación, no requisito. |

## No verificado en esta revisión

- Streaming con marcas de agua, compactación y costos no se revisaron en fuentes primarias para esta versión de la skill.
