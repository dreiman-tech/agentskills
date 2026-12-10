# Fuentes de database-engineer

Consultadas el 2026-12-10 abriendo cada página. La columna «Respalda» indica qué parte de la skill se apoya en ella. Una página de resumen no equivale a leer el estándar o el artículo completo: confirma los detalles en la fuente antes de citar cifras o numeración.

| Fuente | Respalda |
|---|---|
| [PostgreSQL, Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) | EXPLAIN no ejecuta; EXPLAIN ANALYZE sí ejecuta y causa efectos secundarios (envolver DML en transacción con ROLLBACK); filas estimadas vs reales; BUFFERS; estadísticas por ANALYZE; límites de la medición. |
| [Microsoft Learn, Monitor performance by using the Query Store](https://learn.microsoft.com/en-us/sql/relational-databases/performance/monitoring-performance-by-using-the-query-store) | Qué captura Query Store; regresiones de plan; forzar plan; disponibilidad y límites (solo DML, no activo por defecto en SQL Server 2016–2019). |
| [Markus Winand, Use The Index, Luke](https://use-the-index-luke.com/) | Orden de columnas, funciones sobre columnas indexadas, índices concatenados y los costos de indexar de más. |
| [Delta Lake, Table deletes, updates, and merges](https://docs.delta.io/latest/delta-update.html) | Semántica de MERGE y errores por múltiples coincidencias. |

## No verificado en esta revisión

- No se verificó documentación oficial de MySQL, Synapse ni Databricks SQL para esta versión; el bloque por motor de references/motores.md conserva el texto original del repositorio para esos motores: confírmalo con la documentación de la versión usada.
