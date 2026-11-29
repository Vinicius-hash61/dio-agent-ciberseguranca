#!/bin/bash
# Uso: bash evidencias/rodar.sh <prompt.txt> <saida.md>   (rodar na raiz do projeto: o Hermes le o AGENTS.md da pasta atual)
cd "$(dirname "$0")/.." || exit 1
export PYTHONIOENCODING=utf-8
inicio=$(date +%s)
{ echo "<!-- perfil dio | modelo qwen3.5-hermes:4b (Ollama local) | $(date '+%F %T') | skill presente: $([ -f skills/vulnerability-analysis/SKILL.md ] && echo sim || echo nao) | precarregada: ${SKILLS:-nenhuma} -->"
  echo "## Pergunta"; cat "$1"; echo; echo "## Resposta"
  hermes -p dio -t file,skills ${SKILLS:+--skills "$SKILLS"} --usage-file "${2%.md}.uso.json" -z "$(cat "$1")"; } > "$2" 2>&1
echo "codigo=$? segundos=$(( $(date +%s) - inicio ))"
git status --short
