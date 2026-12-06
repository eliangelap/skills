---
name: github-pr-creation
description: "Crie Pull Requests no GitHub com gh, atribuindo-os à pessoa autenticada e redigindo uma descrição detalhada em português do Brasil. Use quando a solicitação for abrir uma PR; não use apenas para revisar uma PR existente."
---

# Criação de Pull Request no GitHub

Crie a Pull Request (PR) com `gh`. A pessoa autenticada no `gh` deve ser sempre definida como assignee. Toda a descrição, incluindo título e seções, deve estar em português do Brasil.

## Execução com `gh`

- **Regra obrigatória de acesso ao GitHub:** execute toda operação que acesse o GitHub fora do sandbox desde a primeira tentativa, inclusive consultas somente de leitura, verificações de autenticação, chamadas à API, criação, atualização e verificações posteriores.
- Para cada chamada de terminal que execute `gh` ou um comando Git que acesse um remoto GitHub (por exemplo, `git ls-remote`, `git fetch`, `git pull` e `git push`), informe `sandbox_permissions: "require_escalated"` e uma justificativa curta e específica, quando essa interface estiver disponível.
- Não tente executar esses comandos dentro do sandbox antes de solicitar a elevação. A regra também vale para comandos em pipelines, substituições de comando, scripts, subprocessos e novas tentativas.
- Reutilize a autenticação local da pessoa usuária. Não leia, imprima, copie ou substitua credenciais manualmente; não use `curl`, tokens ou outro cliente HTTP como alternativa.
- Respeite as permissões reais do ambiente e o fluxo de aprovação da ferramenta. Se a execução fora do sandbox não estiver disponível ou for negada, informe o bloqueio e não tente contorná-lo. A autorização para execução fora do sandbox não substitui a aprovação exigida para ações que alterem o GitHub ou publiquem código.
- Comandos exclusivamente locais, como `git status`, `git diff` e `git log`, não exigem elevação por esta regra.
- Execute os comandos no diretório do repositório-alvo. Use `gh <comando> --help` para confirmar opções se a versão instalada divergir das instruções abaixo.

### Identificar repositório, autenticação e assignee

Use `gh repo view` para consultar os metadados do repositório atual e `gh api user` para obter o login autenticado. `gh api` aceita `--jq` para selecionar campos JSON.

```bash
git rev-parse --show-toplevel
git remote get-url origin
gh auth status
repo_name="$(gh repo view --json nameWithOwner --jq '.nameWithOwner')"
target_branch="$(gh repo view --json defaultBranchRef --jq '.defaultBranchRef.name')"
assignee="$(gh api user --jq '.login')"
```

Se `repo_name`, `target_branch` ou `assignee` estiver vazio, ou qualquer comando falhar, interrompa o fluxo e resolva a autenticação ou a identificação do repositório antes de criar a PR. Use o login retornado em `assignee`; não fixe um usuário.

### Preparar a PR

Identifique a branch de origem atual. Se a pessoa usuária informar uma branch de destino, ela substitui `target_branch`; caso contrário, use a branch padrão do repositório. Não crie PR a partir de HEAD destacado nem quando origem e destino forem iguais.

```bash
source_branch="$(git branch --show-current)"
test -n "$source_branch"
test "$source_branch" != "$target_branch"
git rev-parse --verify --quiet "${target_branch}^{commit}"
git rev-parse --verify --quiet "${source_branch}^{commit}"
git log --oneline "${target_branch}..${source_branch}"
git diff --stat "${target_branch}...${source_branch}"
git diff --check "${target_branch}...${source_branch}"
git ls-remote --exit-code --heads origin "$source_branch"
```

Os comandos de comparação devem evidenciar os commits e o diff que serão publicados. Se não houver commits ou diff relevantes, pare e informe a situação. `git ls-remote` confirma que a branch de origem está publicada no remoto `origin`. Se ela não estiver publicada, não crie a PR: `gh pr create` pode publicar uma branch ausente. Peça autorização explícita para fazer push e só prossiga depois que a branch estiver disponível no remoto.

Use `--head` para apontar a branch já publicada. Para uma branch no mesmo repositório, informe seu nome; para branch de fork, use `OWNER:BRANCH`. Confirme qual remoto contém a branch e use o owner correspondente. Não faça push, commit, alteração de código, adicione labels, reviewers, milestone ou configure auto-merge, salvo quando isso tiver sido solicitado ou já fizer parte do escopo aprovado.

Não é necessário consultar previamente se existe PR aberta para a branch. Essa consulta fica reservada para recuperar com segurança uma possível criação após uma falha.

Baseie o título e a descrição no diff, nos commits, na demanda relatada e nos testes efetivamente executados. Não invente requisitos, validações, impactos ou resultados. Quando uma informação importante não estiver disponível, registre a limitação de forma objetiva ou peça esclarecimento antes de criar a PR se ela impedir uma descrição fiel.

### Descrição em português do Brasil

Para PRs comuns, escreva uma descrição detalhada com esta estrutura, omitindo somente se não se aplicar:

```markdown
## Contexto

<problema, necessidade ou oportunidade que motivou a demanda>

## Requisitos atendidos

- <requisito funcional ou técnico atendido>

## Implementação

- <mudança realizada e como ela atende ao requisito>

## Motivos e impacto

- <por que a solução foi adotada e efeito esperado>

## Pontos de atenção

- <riscos, dependências, compatibilidade, rollout ou lacunas conhecidas>

## Validação

- <testes, verificações ou motivo de não terem sido executados>
```

Considere como hotfix somente quando a pessoa usuária o indicar ou houver evidência inequívoca no contexto ou na convenção da branch. Para um hotfix, mantenha as seções pertinentes e acrescente:

```markdown
## Correção aplicada

- <defeito corrigido e comportamento anterior>
- <comportamento esperado após a correção>

## Motivo da urgência

<impacto operacional, risco ou incidente que justifica o hotfix>
```

Explique com precisão o que foi corrigido, a causa ou motivação conhecida, o impacto e as verificações. Não declare causa-raiz se ela não tiver sido comprovada.

### Criar, recuperar de falha e confirmar

Monte a descrição em um arquivo temporário para preservar quebras de linha e Markdown. O `trap` remove somente esse arquivo ao término do shell.

```bash
description_file="$(mktemp "${TMPDIR:-/tmp}/github-pr-description.XXXXXX.md")"
trap 'rm -f "$description_file"' EXIT

cat > "$description_file" <<'EOF'
## Contexto

<contexto confirmado>

## Requisitos atendidos

- <requisito confirmado>

## Implementação

- <mudança confirmada>

## Motivos e impacto

- <motivo e impacto confirmados>

## Pontos de atenção

- <risco, dependência ou lacuna conhecida>

## Validação

- <testes executados ou motivo de não execução>
EOF
```

Crie a PR com título, corpo, branch de origem, assignee e repositório definidos explicitamente. `gh pr create` não oferece uma opção equivalente a `--push=false`; por isso, confirme a branch no remoto antes de executá-lo. Não use `--dry-run` como garantia de ausência de push: essa opção pode publicar alterações.

```bash
pr_title="<título em português baseado no diff e na demanda>"

gh pr create \
  --repo "$repo_name" \
  --base "$target_branch" \
  --head "$source_branch" \
  --title "$pr_title" \
  --body-file "$description_file" \
  --assignee "$assignee"
```

Para PR a partir de fork, defina `head` como `<owner>:<branch>` e mantenha `--repo` apontando para o repositório de destino.

Depois da criação, consulte a PR pela branch de origem e confirme número, URL, branches e assignee com saída estruturada:

```bash
gh pr view "$source_branch" \
  --repo "$repo_name" \
  --json number,url,headRefName,baseRefName,assignees \
  --jq '{number, url, headRefName, baseRefName, assignees: [.assignees[].login]}'
```

Se `gh pr create` falhar, guarde o erro da tentativa e não a repita. Primeiro verifique se a criação foi concluída apesar da falha, usando `gh pr list` filtrado pela branch de origem e consultando os detalhes encontrados. Se houver PR, confirme seus dados e informe-os; se a consulta não encontrar PR, informe o erro original e peça orientação antes de uma nova tentativa.

Informe à pessoa usuária número, URL, branches e assignee, juntamente com um resumo conciso do conteúdo publicado.
