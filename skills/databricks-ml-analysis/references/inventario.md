# Inventario de los modelos (solo lectura)

Estado: **PROPUESTO**. Estos comandos no se ejecutaron contra ningún workspace en esta revisión. Verifica la sintaxis con `-h` y las columnas con `DESCRIBE` antes de usarlos. Sustituye `<P>` por el perfil que el usuario eligió.

## 1. Modelos, versiones y alias

```bash
databricks catalogs list --profile <P>
databricks schemas list <CATALOG> --profile <P>
databricks registered-models list --catalog-name <CATALOG> --schema-name <SCHEMA> --profile <P>   # confirma flags con -h
```

En Python (MLflow, registro en UC):

```python
import mlflow
from mlflow.tracking import MlflowClient
mlflow.set_registry_uri("databricks-uc")
c = MlflowClient()
m = c.get_registered_model("catalogo.esquema.modelo")
print(m.aliases)                      # alias -> versión
for v in c.search_model_versions("name='catalogo.esquema.modelo'"):
    print(v.version, v.run_id, v.creation_timestamp, v.tags)
```

Registra por versión: `run_id` de origen, alias, fecha, tags y si la versión tiene firma.

## 2. Métricas por versión

Con el `run_id` de cada versión: `c.get_run(run_id).data.metrics` y `.params`. Compara solo versiones evaluadas sobre la misma partición. Si no hay métricas registradas, es una brecha, no un cero.

## 3. Linaje de entrenamiento

Pestaña Lineage de la versión del modelo (requiere `mlflow.log_input` al entrenar). Hacia atrás desde una tabla, con las tablas de sistema de linaje (columnas verificadas en la documentación):

```sql
SELECT DISTINCT source_table_full_name
FROM system.access.table_lineage
WHERE target_table_full_name = 'catalogo.esquema.tabla';
```

## 4. Consumo

- Endpoints: `databricks serving-endpoints list --profile <P>` y `get <NOMBRE>`; revisa `state.ready` y `state.config_update`.
- Jobs de scoring: `databricks jobs list --profile <P>`; luego el historial de ejecuciones del job.

## 5. System tables

Tablas relevantes según la documentación: `system.billing.usage`, `system.serving.served_entities`, `system.serving.endpoint_usage`, `system.mlflow.experiments_latest`, `system.mlflow.runs_latest`, `system.mlflow.run_metrics_history`, `system.lakeflow.job_run_timeline`. Requieren `USE CATALOG` sobre `system` y `USE SCHEMA` y `SELECT` sobre el esquema. Descubre columnas con:

```bash
databricks experimental aitools tools discover-schema system.mlflow.runs_latest --profile <P>
```

Respeta los nombres literalmente, con comillas invertidas si tienen guiones.
