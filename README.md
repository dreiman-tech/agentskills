# AI / DS Agent Skills

Biblioteca de 17 skills independientes para ingeniería, datos e IA. Cada carpeta bajo `skills/` es una skill en el formato abierto de [Agent Skills](https://agentskills.io/specification):

```
skills/<nombre>/
├── SKILL.md                    # metadatos + procedimiento (≤500 líneas)
├── references/fuentes.md       # fuentes primarias consultadas y qué respalda cada una
├── evals/evals.json            # casos de prueba con aserciones
└── evals/trigger_queries.json  # consultas que deben y no deben activar la skill
```

Algunas skills añaden más archivos en `references/` (por ejemplo `database-engineer`), que la skill indica cuándo leer.

## Catálogo

| Skill | Úsala para | No la uses para |
|---|---|---|
| `enterprise-architect` | Arquitectura de sistemas, trade-offs, diagramas C4, ADR | Infraestructura cloud concreta (`cloud-architect`) |
| `cloud-architect` | Diseño cloud en Azure, gobierno, costo, resiliencia | Decisiones empresariales amplias (`enterprise-architect`) |
| `ai-agent-engineer` | Agentes LLM, RAG, MCP, guardrails | Medir calidad (`llm-evaluator`) |
| `llm-evaluator` | Evaluar LLMs, agentes y RAG; jueces LLM | Construir el agente (`ai-agent-engineer`) |
| `data-scientist` | Modelado, forecasting, experimentos, fuga de datos | Pipelines (`data-engineer`) |
| `data-engineer` | ETL/ELT, lakehouse, MERGE idempotente | Consultas SQL puntuales (`database-engineer`) |
| `database-engineer` | SQL, índices, esquemas, equivalencia de consultas | Ingestión y lakehouse (`data-engineer`) |
| `security-auditor` | Auditoría de seguridad con autorización | Revisión de calidad (`code-reviewer`) |
| `code-reviewer` | Revisión de PR y diffs | Implementar cambios (`software-engineer`) |
| `software-engineer` | Implementar funcionalidades y correcciones | Interfaces web (`frontend-engineer`) |
| `qa-engineer` | Estrategia y calidad de pruebas | Evaluar LLMs (`llm-evaluator`) |
| `frontend-engineer` | Interfaces web accesibles (WCAG 2.2) | Lógica de servidor (`software-engineer`) |
| `technical-writer` | README, guías, runbooks, referencia | Artículos científicos (`research-scientist`) |
| `research-scientist` | Revisión de literatura, diseño de estudios | Entrenar modelos (`data-scientist`) |
| `git-engineer` | Git, GitHub, CI/CD seguro | Revisar el contenido del código (`code-reviewer`) |
| `performance-engineer` | Latencia, throughput, cuellos de botella, SLO | Planes de una consulta SQL (`database-engineer`) |
| `databricks-ml-analysis` | Auditar y mejorar modelos ML ya desplegados en Databricks (Unity Catalog, MLflow, serving, linaje, costo) | Entrenar desde cero o operar endpoints (skills `databricks-*` de Databricks) |

Catálogo completo: enterprise-architect, ai-agent-engineer, data-scientist, security-auditor, code-reviewer, software-engineer, qa-engineer, data-engineer, llm-evaluator, research-scientist, cloud-architect, frontend-engineer, technical-writer, git-engineer, performance-engineer, database-engineer, databricks-ml-analysis.

## Cómo se construyen y se mantienen

- **Fuentes primarias.** Cada afirmación técnica específica se apoya en una fuente enlazada en `references/fuentes.md` (estándares, documentación oficial, artículos). Lo que no se pudo verificar figura en la sección «No verificado».
- **Estados de confianza.** Las skills obligan a etiquetar conclusiones como VERIFICADO (con evidencia), NO VERIFICADO o PROPUESTO.
- **Evaluación primero.** Cada skill trae casos de prueba y consultas de activación. Antes de cambiar una skill, ejecuta las evaluaciones con y sin ella; ver [docs/EVALUACION.md](docs/EVALUACION.md). Los casos incluidos son la línea base pendiente de ejecutar: todavía no hay resultados medidos.
- **Validación automática.** `python scripts/validate_skills.py` aplica la especificación y las políticas del repositorio; `python -m unittest discover -s tests` prueba el validador. Ambos corren en CI.

## Instalación

**Claude Code.** Copia las carpetas de `skills/` a `~/.claude/skills/` (personal) o `.claude/skills/` dentro del proyecto.

**Claude (aplicación web).** Genera los ZIP con `python scripts/package_skills.py` y súbelos desde la interfaz de Skills, si tu plan la ofrece.

**Codex.** Copia las carpetas de `skills/` a `~/.agents/skills/` o a `<repo>/.agents/skills/`; Codex escanea `.agents/skills` desde el directorio de trabajo hasta la raíz del repositorio. Invoca por ejemplo `$enterprise-architect`. Consulta la documentación vigente de tu cliente.

**ChatGPT.** Si tu cuenta dispone de Skills nativas, importa cada carpeta como ZIP individual con `SKILL.md` en su raíz. Si no, añade los `SKILL.md` como archivos de un proyecto e indica que consulte el correspondiente antes de trabajar. Esto no equivale a una instalación nativa.

Las instrucciones no sustituyen permisos, aislamiento, pruebas ni controles ejecutables. No se incluyen datos privados ni secretos.

Referencias: <https://agentskills.io/>, <https://developers.openai.com/codex/skills/>
