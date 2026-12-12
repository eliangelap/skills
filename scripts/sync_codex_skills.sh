#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${SKILLS_REPO_URL:-git@github.com:eliangelap/skills.git}"
BRANCH="${SKILLS_BRANCH:-develop}"
DESTINATION="${CODEX_SKILLS_DIR:-${HOME}/.agents/skills}"
DRY_RUN=0
BACKUP=0
BACKUP_ROOT=""
fail() { echo "$*" >&2; exit 1; }
while (( $# )); do
  case "$1" in
    --dry-run) DRY_RUN=1; shift ;;
    --backup) BACKUP=1; shift ;;
    --backup-dir)
      [[ $# -ge 2 && -n "$2" && "$2" != --* ]] || fail 'Informe o diretório de backup.'
      BACKUP=1; BACKUP_ROOT="$2"; shift 2 ;;
    --help|-h)
      echo 'Uso: sync_codex_skills.sh [--dry-run] [--backup] [--backup-dir CAMINHO]'
      exit 0 ;;
    *) fail "Opção desconhecida: $1" ;;
  esac
done
for command in git rsync mktemp; do
  command -v "$command" >/dev/null 2>&1 || fail "Dependência ausente: $command"
done
# Resolve caminhos existentes e componentes ainda inexistentes sem GNU realpath.
canonical() {
  local path="$1" parent leaf
  [[ "$path" = /* ]] || path="$PWD/$path"
  if [[ -d "$path" ]]; then (cd -P -- "$path" && pwd -P); return; fi
  [[ ! -e "$path" && ! -L "$path" ]] || return 1
  parent="$(dirname "$path")"; leaf="$(basename "$path")"
  [[ "$leaf" != . && "$leaf" != .. ]] || return 1
  parent="$(canonical "$parent")" || return 1
  printf '%s/%s\n' "${parent%/}" "$leaf"
}
[[ ! -L "$DESTINATION" ]] || fail 'Destino não pode ser link simbólico.'
DESTINATION="$(canonical "$DESTINATION")" || fail 'Destino inválido.'
[[ "$DESTINATION" != / ]] || fail 'Destino não pode ser a raiz.'
BACKUP_ROOT="${BACKUP_ROOT:-${DESTINATION}-backups}"
if (( BACKUP )); then
  BACKUP_ROOT="$(canonical "$BACKUP_ROOT")" || fail 'Diretório de backup inválido.'
  case "$BACKUP_ROOT/" in "$DESTINATION/"*) fail 'Backup deve ficar fora do destino.' ;; esac
fi
TMP_DIR="$(mktemp -d)"
trap 'rm -rf -- "$TMP_DIR"' EXIT

echo "Baixando $REPO_URL (branch: $BRANCH)..."
git clone --quiet --depth 1 --branch "$BRANCH" -- "$REPO_URL" "$TMP_DIR/repo"

# Valida todas as skills antes de modificar o destino.
skills=()
found=0
for skill_file in "$TMP_DIR"/repo/*/SKILL.md; do
  [[ -f "$skill_file" && ! -L "$skill_file" ]] || continue
  skill_dir="$(dirname "$skill_file")"
  [[ ! -L "$skill_dir" ]] || continue
  skill_name="$(basename "$skill_dir")"
  target="$DESTINATION/$skill_name"
  [[ ! -L "$target" ]] || fail "Destino simbólico: $target"
  [[ ! -e "$target" || -d "$target" ]] || fail "Destino inválido: $target"
  skills+=("$skill_dir")
  found=$((found + 1))
done
(( found > 0 )) || fail 'Nenhuma skill encontrada (diretórios com SKILL.md).'

if (( BACKUP && ! DRY_RUN )); then
  command -v cp >/dev/null 2>&1 || fail 'Dependência ausente: cp'
  mkdir -p -- "$BACKUP_ROOT"
  backup_run="$(mktemp -d "$BACKUP_ROOT/$(date -u +%Y%m%dT%H%M%SZ).XXXXXX")"

  # Copia todas as skills existentes antes de qualquer rsync --delete.
  # O backup não depende do comportamento de exclusões do rsync instalado.
  for skill_dir in "${skills[@]}"; do
    skill_name="$(basename "$skill_dir")"
    target="$DESTINATION/$skill_name"
    [[ -d "$target" ]] || continue
    cp -pPR "$target" "$backup_run/$skill_name" ||
      fail "Falha ao copiar a skill $skill_name. Sincronização não iniciada. Backup incompleto: $backup_run"
  done
  echo "Backup: $backup_run"
fi
if (( ! DRY_RUN )); then
  mkdir -p -- "$DESTINATION"
fi
count=0
changed=0
for skill_dir in "${skills[@]}"; do
  skill_name="$(basename "$skill_dir")"
  target="$DESTINATION/$skill_name"
  args=(-a --no-times --delete --checksum --itemize-changes --exclude='.git/' --out-format='%i %n%L')
  if (( DRY_RUN )); then
    args+=(--dry-run)
    # Uma skill inexistente é comparada com um diretório vazio temporário.
    if [[ ! -d "$target" ]]; then
      target="$TMP_DIR/empty/$skill_name"
      mkdir -p -- "$target"
    fi
  else
    mkdir -p -- "$target"
  fi
  echo "Skill: $skill_name"
  changes="$(rsync "${args[@]}" -- "$skill_dir/" "$target/")"
  if [[ -n "$changes" ]]; then
    printf '%s\n' "$changes"
    changed=$((changed + 1))
  else
    echo 'Sem alterações.'
  fi
  count=$((count + 1))
done
if (( DRY_RUN )); then
  echo "Simulação: $count skills verificadas; $changed com alterações."
else
  echo "Concluído: $count skills verificadas; $changed com alterações."
  echo 'Inicie uma nova sessão do Codex para carregar as versões atualizadas.'
fi
