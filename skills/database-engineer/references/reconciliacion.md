# Plantillas de reconciliación

Úsalas en el quality gate de la skill: comparan una consulta de referencia (`baseline`) con la candidata sobre el mismo snapshot y parámetros. Sustituye tablas y columnas. Ejecútalas solo en un entorno autorizado.

## 1. Conteos y claves

```sql
SELECT 'baseline' AS origen, COUNT(*) AS filas, COUNT(DISTINCT id) AS claves_distintas FROM baseline
UNION ALL
SELECT 'candidata', COUNT(*), COUNT(DISTINCT id) FROM candidata;
```

## 2. Diferencias de filas incluyendo multiplicidad

`EXCEPT` por sí solo compara conjuntos y no detecta que una fila aparezca más veces en un lado. Esta forma agrupa por todas las columnas, compara la cantidad de repeticiones y trata `NULL` como igual a `NULL`. Probada en SQLite 3.53 con datos sintéticos (duplicados, `NULL`, filas faltantes y sobrantes); la sintaxis `FULL OUTER JOIN` requiere que el motor la soporte (si no, une dos `LEFT JOIN` con `UNION ALL`).

```sql
WITH b AS (SELECT id, region, monto, COUNT(*) AS n FROM baseline  GROUP BY id, region, monto),
     c AS (SELECT id, region, monto, COUNT(*) AS n FROM candidata GROUP BY id, region, monto)
SELECT COALESCE(b.id, c.id)         AS id,
       COALESCE(b.region, c.region) AS region,
       COALESCE(b.monto, c.monto)   AS monto,
       COALESCE(b.n, 0)             AS n_baseline,
       COALESCE(c.n, 0)             AS n_candidata
FROM b FULL OUTER JOIN c
  ON  (b.id     = c.id     OR (b.id     IS NULL AND c.id     IS NULL))
  AND (b.region = c.region OR (b.region IS NULL AND c.region IS NULL))
  AND (b.monto  = c.monto  OR (b.monto  IS NULL AND c.monto  IS NULL))
WHERE b.n IS NULL OR c.n IS NULL OR b.n <> c.n;
```

Resultado esperado cuando son equivalentes: cero filas. Cada fila devuelta es una diferencia: sobrante en la candidata, faltante o distinta cantidad de repeticiones.

Ejemplo de la prueba: con `baseline` = {(1,N,10), (2,NULL,20), (3,S,30), (3,S,30), (4,S,40)} y `candidata` = {(1,N,10), (2,NULL,20), (3,S,30), (5,S,50)}, `EXCEPT` en ambas direcciones solo informa (4,S,40) y (5,S,50) y pasa por alto que (3,S,30) aparece dos veces en un lado y una en el otro; la consulta de arriba devuelve las tres diferencias.

## 3. Totales por segmento

```sql
SELECT periodo, SUM(monto) AS total, COUNT(*) AS filas FROM baseline  GROUP BY periodo
-- compara contra el mismo agrupamiento sobre la candidata
```

Un hash o checksum sirve solo como cribado, no como prueba de equivalencia.
