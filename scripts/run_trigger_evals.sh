#!/usr/bin/env bash
# Mide la tasa de activación de una skill con la CLI de Claude Code.
# Uso: bash scripts/run_trigger_evals.sh <skill> [corridas]
# Requiere: claude (CLI de Claude Code), jq, y la skill instalada y descubrible por el cliente.
# Salida: JSON con la tasa de activación por consulta y el resumen de aprobadas.
set -euo pipefail

SKILL="${1:?Uso: $0 <skill> [corridas]}"
RUNS="${2:-3}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
QUERIES="$ROOT/skills/$SKILL/evals/trigger_queries.json"
THRESHOLD=0.5   # umbral de la guía de agentskills.io

[ -f "$QUERIES" ] || { echo "No existe $QUERIES" >&2; exit 1; }
command -v claude >/dev/null || { echo "Falta la CLI 'claude'" >&2; exit 1; }
command -v jq >/dev/null || { echo "Falta 'jq'" >&2; exit 1; }

check_triggered() {
  claude -p "$1" --output-format json 2>/dev/null \
    | jq -e --arg skill "$SKILL" \
      'any(.messages[].content[]?; .type == "tool_use" and .name == "Skill" and .input.skill == $skill)' \
      >/dev/null 2>&1
}

count=$(jq length "$QUERIES")
for i in $(seq 0 $((count - 1))); do
  query=$(jq -r ".[$i].query" "$QUERIES")
  expected=$(jq -r ".[$i].should_trigger" "$QUERIES")
  hits=0
  for _ in $(seq 1 "$RUNS"); do
    if check_triggered "$query"; then hits=$((hits + 1)); fi
  done
  jq -n --arg q "$query" --argjson e "$expected" --argjson h "$hits" --argjson r "$RUNS" --argjson t "$THRESHOLD" \
    '{query:$q, should_trigger:$e, hits:$h, runs:$r, rate:($h/$r), passed:(if $e then ($h/$r) > $t else ($h/$r) <= $t end)}'
done | jq -s '{results: ., passed: (map(select(.passed)) | length), total: length}'
