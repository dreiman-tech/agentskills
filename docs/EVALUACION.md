# Evaluación de las skills

Método basado en la guía de [evaluación de skills](https://agentskills.io/skill-creation/evaluating-skills) y de [optimización de descripciones](https://agentskills.io/skill-creation/optimizing-descriptions) de agentskills.io, y en las [buenas prácticas de autoría](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) de Anthropic.

## Estado actual

Los casos de `evals/` están escritos pero **no se han ejecutado**; no hay resultados medidos. Cualquier mejora atribuida a una skill es hasta hoy una hipótesis. Registra aquí los resultados al ejecutarlos.

## 1. Calidad de la salida

Por cada caso de `evals/evals.json`:

1. Ejecuta el prompt dos veces en contexto limpio: **con** la skill y **sin** ella (o con la versión anterior copiada a una carpeta de instantánea).
2. Guarda las salidas en `<skill>-workspace/iteration-N/<caso>/{with_skill,without_skill}/outputs/`, junto con tokens y duración.
3. Califica cada aserción como PASA o FALLA con evidencia citada de la salida. Usa un script cuando la comprobación sea mecánica.
4. Calcula la tasa de aprobación por configuración y la diferencia. Descarta o reemplaza aserciones que pasan siempre en ambas configuraciones (no miden la skill) y revisa las que fallan siempre.
5. Lee las transcripciones, no solo el resultado. Revisión humana de los casos con quejas concretas.
6. Con varias corridas por caso, reporta media y desviación; con una sola, no concluyas sobre diferencias pequeñas.

## 2. Activación (descripción)

`evals/trigger_queries.json` contiene consultas que deben activar la skill y consultas cercanas que no. Ejecuta cada consulta ≥3 veces y calcula la tasa de activación; pasa una consulta positiva si supera 0,5 y una negativa si queda por debajo.

```bash
bash scripts/run_trigger_evals.sh <skill> [corridas]
```

El script usa la CLI de Claude Code y detecta la llamada a la herramienta `Skill`; adáptalo si usas otro cliente. **No se ha ejecutado en esta revisión.**

Si optimizas la descripción, separa ~60 % de las consultas para ajuste y ~40 % para validación, no uses la validación para decidir los cambios y elige la mejor iteración por su tasa de validación. Mantén ≤1024 caracteres.

## 3. Criterios de aceptación de un cambio

- La tasa de aprobación con skill supera a la de sin skill en los casos afectados.
- Ninguna consulta negativa pasa a activar la skill.
- El costo en tokens y tiempo es proporcional a la mejora.
