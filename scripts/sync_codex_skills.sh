#!/usr/bin/env bash
set -euo pipefail

# Sincroniza as skills da branch develop do GitHub com o Codex local.
REPO_URL="${SKILLS_REPO_URL:-git@github.com:eliangelap/skills.git}"
BRANCH="${SKILLS_BRANCH:-develop}"
DESTINATION="${CODEX_SKILLS_DIR:-${HOME}/.agents/skills}"

for command in git rsync mktemp; do
  command -v "$command" >/dev/null 2>&1 || {
    echo "Dependência ausente: $command" >&2
    exit 1
  }
done

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

echo "Baixando $REPO_URL (branch: $BRANCH)..."
git clone --quiet --depth 1 --branch "$BRANCH" -- "$REPO_URL" "$TMP_DIR/repo"
mkdir -p -- "$DESTINATION"

count=0
for skill_file in "$TMP_DIR"/repo/*/SKILL.md; do
  [[ -f "$skill_file" && ! -L "$skill_file" ]] || continue
  skill_dir="$(dirname "$skill_file")"
  [[ ! -L "$skill_dir" ]] || continue
  skill_name="$(basename "$skill_dir")"

  # --delete remove arquivos obsoletos apenas da skill gerenciada,
  # sem apagar outras skills locais que não existem neste repositório.
  mkdir -p -- "$DESTINATION/$skill_name"
  rsync -a --delete --exclude='.git/' -- "$skill_dir/" "$DESTINATION/$skill_name/"
  echo "Atualizada: $skill_name"
  count=$((count + 1))
done

if (( count == 0 )); then
  echo "Nenhuma skill encontrada (diretórios com SKILL.md)." >&2
  exit 1
fi

echo "Concluído: $count skills sincronizadas em $DESTINATION"
echo "Inicie uma nova sessão do Codex para carregar as versões atualizadas."
