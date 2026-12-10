# Adaptación por motor

Lee este archivo cuando vayas a prescribir sintaxis o capacidades de un motor concreto.

## Texto original de la skill (sin verificar contra documentación para esta versión salvo lo marcado)

- SQL Server / Azure SQL: catálogos sys.*, Query Store y DMVs según permisos; planes estimados/reales, SET STATISTICS IO/TIME en sesión de diagnóstico autorizada; revisa conversiones, parameter sensitivity, memory grants y blocking. Evalúa RCSI/snapshot con DBA, no lo actives automáticamente.
- PostgreSQL: pg_catalog, pg_stat_statements si está habilitado, EXPLAIN; EXPLAIN (ANALYZE, BUFFERS) ejecuta la consulta. Considera VACUUM/ANALYZE, MVCC, índices parciales y CREATE INDEX CONCURRENTLY con restricciones propias.
- MySQL: information_schema, performance_schema, EXPLAIN; verifica versión, InnoDB, índices compuestos, collation y comportamiento transaccional del DDL.
- Synapse: distingue dedicated SQL pool de serverless; analiza distribución, movimiento de datos, skew, estadísticas, columnstore y archivos/particiones según modalidad.
- Databricks SQL / Delta: inspecciona EXPLAIN y query profile, pruning, data skipping, shuffle, skew, tamaño de archivos y layout. Evalúa liquid clustering, OPTIMIZE y otras capacidades según runtime y tabla; no propongas índices B-tree tradicionales como solución genérica. No ejecutes VACUUM sin revisar retención, lectores y recuperación.
- Consulta documentación oficial de la versión antes de prescribir sintaxis o capacidades específicas.

## Verificado en documentación primaria (consultada el 2026-12-10)

- **PostgreSQL** ([Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)): `EXPLAIN ANALYZE` ejecuta la sentencia y activa `BUFFERS` implícitamente; para DML úsalo dentro de `BEGIN; … ROLLBACK;`. Ejecuta `VACUUM ANALYZE` antes de comparar planes. Compara filas estimadas con reales y multiplica los valores por `loops`. En tablas pequeñas casi siempre se elige un recorrido secuencial, así que no extrapoles.
- **SQL Server / Azure SQL** ([Query Store](https://learn.microsoft.com/en-us/sql/relational-databases/performance/monitoring-performance-by-using-the-query-store)): captura texto, planes y estadísticas de ejecución y de espera; permite comparar planes de una misma consulta en el tiempo y detectar regresiones; solo DML; no se puede activar en `master` ni `tempdb`. Activación: `ALTER DATABASE <db> SET QUERY_STORE = ON (OPERATION_MODE = READ_WRITE);` (no la ejecutes en producción sin autorización). Estados por defecto según versión y plataforma: ver la página.
- **Indexación general** ([Use The Index, Luke](https://use-the-index-luke.com/)): cubre Db2, MySQL, Oracle, PostgreSQL y SQL Server con notas por proveedor.
- **Delta Lake / Databricks** ([Delta MERGE](https://docs.delta.io/latest/delta-update.html)): deduplica el origen del `MERGE`; ciertas cláusulas dependen de la versión.
