# Skills de desenvolvimento

Repositório de skills reutilizáveis para desenvolvimento de software, arquitetura, code review, testes, integração e engenharia de prompts com Codex.

**Fonte oficial:** [eliangelap/skills](https://github.com/eliangelap/skills), branch `develop`.

## Estrutura

Cada skill fica em um diretório na raiz do repositório e possui um arquivo `SKILL.md`. Arquivos auxiliares, como `references/`, scripts e templates, permanecem junto da respectiva skill.

Exemplos: `nodejs-development/`, `reactjs-development/`, `code-review-nodejs/`, `code-review-reactjs/`, `design-patterns/`, `frontend-design/` e `codex-prompt-architect/`.

## Sincronizar as skills com o Codex local

O script `scripts/sync_codex_skills.sh` baixa a versão atual da branch `develop` por SSH e copia **cada skill completa** para `~/.agents/skills/`, o diretório global de skills do Codex. Ele atualiza as skills do repositório, remove arquivos obsoletos *dentro de cada skill sincronizada* e preserva quaisquer outras skills locais.

**Pré-requisitos:** Git, rsync, Bash e acesso SSH ao GitHub.

Execute diretamente, sem clonar o repositório:

```bash
curl -fsSL https://raw.githubusercontent.com/eliangelap/skills/develop/scripts/sync_codex_skills.sh | bash
```

Se já tiver um clone local:

```bash
git switch develop
git pull --ff-only origin develop
bash scripts/sync_codex_skills.sh
```

Para personalizar a origem ou destino:

```bash
SKILLS_BRANCH=develop \
CODEX_SKILLS_DIR="$HOME/.agents/skills" \
bash scripts/sync_codex_skills.sh
```

> O script faz uma sincronização **sob demanda**, não contínua. Reexecute-o após alterações no GitHub. Para conferir o conteúdo antes da execução, abra [scripts/sync_codex_skills.sh](scripts/sync_codex_skills.sh) e utilize o comando com o clone local. O script não remove diretórios de skills que já não existem no repositório; esses devem ser removidos manualmente quando desejado.

### Script completo de sincronização

```bash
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
```

Depois de sincronizar, inicie uma nova sessão do Codex para que as instruções atualizadas sejam carregadas.

## Publicar e validar novas skills no marketplace

Além da cópia local, o projeto oferece um manifesto de plugin Codex em `.codex-plugin/plugin.json` e um catálogo em `.agents/plugins/marketplace.json`. O script Python existente **não instala skills no computador**; ele atualiza apenas a lista de skills no manifesto do plugin.

```bash
python3 -m unittest discover -s scripts -p 'test_sync_skills.py' -v
python3 scripts/sync_skills.py
python3 scripts/sync_skills.py --check
```

Uma GitHub Action registra automaticamente no manifesto os diretórios de skills criados, removidos ou renomeados em pushes para `develop`, conforme a configuração existente. Veja [MARKETPLACE.md](MARKETPLACE.md) para detalhes e permissões necessárias.

Para adicionar e atualizar o marketplace no Codex CLI:

```bash
codex plugin marketplace add git@github.com:eliangelap/skills.git --ref develop
codex plugin marketplace list
codex plugin marketplace upgrade eliangelap-marketplace
```

A atualização do marketplace e a sincronização das pastas locais são operações distintas. Registrar o marketplace **não significa** copiar automaticamente as skills para `~/.agents/skills/`. Evite instalar simultaneamente as mesmas skills pelos dois métodos caso isso cause duplicidade na descoberta.

## Fluxo recomendado

1. Criar ou atualizar a skill em sua pasta, incluindo `SKILL.md` e arquivos auxiliares.
2. Validar o manifesto com `python3 scripts/sync_skills.py --check`.
3. Fazer commit e push para `develop`.
4. Atualizar o marketplace do Codex **ou** executar `bash scripts/sync_codex_skills.sh` na máquina de desenvolvimento.
5. Reiniciar a sessão do Codex para utilizar a versão atualizada.

## Referências

- [Documentação de skills e diretórios do Codex](https://developers.openai.com/api/reference/cli)
- [Documentação de plugins e marketplaces do Codex](https://developers.openai.com/plugins/build/plugins)
- [Configuração do marketplace deste projeto](MARKETPLACE.md)
