# Skills de desenvolvimento

Repositório de skills reutilizáveis para desenvolvimento de software, arquitetura, code review, testes, integração e engenharia de prompts com Codex.

**Fonte oficial:** [eliangelap/skills](https://github.com/eliangelap/skills), branch `develop`.

## Estrutura

Cada skill fica em um diretório na raiz do repositório e possui um arquivo `SKILL.md`. Arquivos auxiliares, como `references/`, scripts e templates, permanecem junto da respectiva skill.

Exemplos: `nodejs-development/`, `reactjs-development/`, `code-review-nodejs/`, `code-review-reactjs/`, `design-patterns/`, `frontend-design/` e `codex-prompt-architect/`.

## Instalar e atualizar o plugin no Codex via HTTPS

Use o Git e uma versão do Codex CLI que ofereça `codex plugin add`. A instalação por HTTPS
dispensa chaves SSH e a clonagem manual do repositório. Se o repositório exigir autenticação,
configure o acesso HTTPS do GitHub no gerenciador de credenciais do Git.

### Primeira instalação

Cadastre o marketplace na branch `develop` e instale o plugin **Development Skills**:

```bash
codex plugin marketplace add https://github.com/eliangelap/skills.git --ref develop
codex plugin add eliangelap-skills@eliangelap-marketplace
```

Abra uma nova sessão do Codex para usar as skills. Quem instala o plugin pelo marketplace
pode pular a seção de sincronização local para evitar habilidades duplicadas.

### Atualizar e verificar

Depois que a publicação no GitHub terminar, atualize o catálogo e confira a versão disponível:

```bash
codex plugin marketplace upgrade eliangelap-marketplace
codex plugin list --marketplace eliangelap-marketplace
```

Compare a versão instalada em **Plugins → Development Skills → Informações** com a
[última versão publicada](https://github.com/eliangelap/skills/releases/latest).
Se a instalação ainda estiver na versão anterior, execute novamente
`codex plugin add eliangelap-skills@eliangelap-marketplace` e abra uma nova sessão.
A cópia importada por ZIP no ChatGPT Web é atualizada separadamente.

### Migrar um cadastro SSH para HTTPS

Se você já cadastrou o marketplace via SSH, confirme o nome com
`codex plugin marketplace list`. Para trocar a origem, remova o cadastro antigo uma única vez
e repita os dois comandos de **Primeira instalação**.

```bash
codex plugin marketplace remove eliangelap-marketplace
```

## Instalar ou atualizar no ChatGPT Web

[Baixar eliangelap-skills.zip](https://github.com/eliangelap/skills/releases/latest/download/eliangelap-skills.zip)
ou consultar as [versões publicadas](https://github.com/eliangelap/skills/releases).

Em **Plugins → Adicionar → Enviar arquivo compactado do plugin**, selecione o ZIP baixado.
Para atualizar uma cópia já importada, abra os detalhes do plugin e use **Enviar nova versão**
quando disponível. O upload no ChatGPT é manual. O ZIP de código-fonte gerado pelo GitHub
tem outra estrutura.

A cada push em `develop`, o workflow [Publish ChatGPT plugin](.github/workflows/publish-plugin.yml)
chama [Sync marketplace skills](.github/workflows/sync-marketplace-skills.yml) para sincronizar
e testar o manifesto antes de empacotar. Mudanças nas skills, nos recursos do plugin, no manifesto
ou no empacotador incrementam o patch da última tag estável `plugin-vX.Y.Z`.
Uma versão superior já definida no manifesto é preservada. Sem mudanças nesses arquivos,
a execução valida o pacote e termina sem criar uma versão.

O job de publicação compara os metadados do ZIP e do manifesto, grava o manifesto na
`develop` e cria a release no commit correspondente. A atualização do marketplace no
desktop continua dependendo da sincronização do cliente.
Também é possível executá-lo manualmente em **Actions**, selecionando `develop`.
O job de publicação baixa o arquivo da release e compara os bytes com o pacote gerado.

O empacotador descobre pastas de skills na raiz pelo arquivo `SKILL.md`, após a
sincronização do manifesto. O ZIP contém `.codex-plugin/plugin.json`
e as skills em `skills/<nome>/`, com seus arquivos auxiliares. Revise todo o conteúdo dessas
pastas antes do push. A validação bloqueia links simbólicos, arquivos ocultos e algumas
extensões de chaves, mas não detecta todos os dados sensíveis.

Para testar localmente, em um ambiente virtual Python 3.12:

```bash
python -m pip install PyYAML==6.0.3
python -m unittest discover -s scripts -p 'test_package_plugin.py' -v
python scripts/package_plugin.py dist/eliangelap-skills.zip
```

## Sincronizar as skills com o Codex local (opcional)

O [script de sincronização](scripts/sync_codex_skills.sh) usa SSH por padrão para baixar a branch `develop` e copia cada skill completa para `~/.agents/skills/`. Remove arquivos obsoletos apenas dentro das skills gerenciadas e preserva outras skills locais.

**Pré-requisitos:** Git, rsync e Bash (Linux ou macOS), acesso ao repositório. Python 3 é necessário apenas para os testes.

Para usar HTTPS nos exemplos desta seção, defina a origem no mesmo terminal antes de executar o script:

```bash
export SKILLS_REPO_URL=https://github.com/eliangelap/skills.git
```

### Fluxo seguro recomendado

```bash
bash scripts/sync_codex_skills.sh --dry-run
bash scripts/sync_codex_skills.sh --backup
```

| Opção | Comportamento |
| --- | --- |
| `--dry-run` | Lista alterações sem criar ou modificar o destino ou backups. |
| `--backup` | Preserva arquivos substituídos ou excluídos. |
| `--backup-dir CAMINHO` | Habilita backup em uma raiz personalizada, fora do destino. |
| `--help` | Exibe a ajuda. |
| Sem argumentos | Sincroniza sem backup, como antes. |

A saída identifica a skill e os caminhos relativos alterados (`>f+++++++++` para arquivo novo, `>fc...` para conteúdo alterado, `*deleting` para exclusão; outros indicadores representam metadados ou tipos de arquivo). A comparação por checksum detecta conteúdo diferente mesmo com tamanho e data iguais. O horário de modificação do clone temporário não é replicado, evitando falsas alterações em execuções sucessivas. A simulação ainda baixa o repositório em um diretório temporário, removido ao final.

### Backups

Por padrão, os backups ficam em `~/.agents/skills-backups/`, ou no caminho do destino com sufixo `-backups`, em subdiretórios exclusivos por execução. Com `--backup` ou `--backup-dir`, o script copia integralmente as pastas de destino já existentes e correspondentes a skills do repositório antes de iniciar a sincronização. Isso preserva arquivos que seriam sobrescritos ou excluídos, sem depender do modo de backup do rsync. Skills novas e skills que existem apenas no destino não entram na cópia. A cópia integral pode usar mais espaço do que o backup incremental anterior.

Se alguma cópia falhar, a sincronização não começa. Um backup incompleto pode ficar na pasta indicada pelo erro; não o use como se fosse completo. Para recuperar um arquivo, copie-o do backup para a skill correspondente. Para voltar toda uma skill ao estado anterior, substitua a pasta atual pela cópia daquela execução depois de revisar os caminhos; mesclar as duas pastas não remove arquivos novos. Não há rollback automático, retenção automática ou garantia de atomicidade. Não edite as skills durante a operação e evite executar sincronizações simultâneas.

### Personalização

```bash
SKILLS_BRANCH=develop \
CODEX_SKILLS_DIR="$HOME/.agents/skills" \
bash scripts/sync_codex_skills.sh --backup-dir "$HOME/skills-backups"
```

`SKILLS_REPO_URL` permite substituir a origem. O modo de simulação também funciona com `--backup`, sem criar o backup. Destinos de skills que sejam links simbólicos são rejeitados.

Sem clone local, baixe o script, revise-o e execute:

```bash
curl -fsSL https://raw.githubusercontent.com/eliangelap/skills/develop/scripts/sync_codex_skills.sh -o sync_codex_skills.sh
bash sync_codex_skills.sh --dry-run
bash sync_codex_skills.sh --backup
```

A sincronização é sob demanda. A branch pode mudar entre a simulação e a execução. Skills removidas do repositório não são apagadas localmente. Inicie uma nova sessão do Codex após sincronizar.

### Testes automatizados

```bash
python3 -m unittest discover -s scripts -p 'test_sync_codex_skills.py' -v
```

Os testes utilizam repositórios Git locais e diretórios temporários, sem acessar o GitHub ou as skills instaladas.

#### Integração contínua (CI)

O workflow [Test Codex skills synchronization](.github/workflows/test-sync-codex-skills.yml)
executa automaticamente os testes de integração do sincronizador local em:

- Linux (`ubuntu-latest`);
- macOS (`macos-latest`).

A execução ocorre em pushes para `develop`, pull requests direcionados
a `develop` e também pode ser iniciada manualmente pela aba Actions do GitHub.

Cada ambiente executa os testes de integração, incluindo simulação,
backup e falhas de cópia, preservação de skills locais, checksum, idempotência,
validação de argumentos e proteção contra destinos inválidos.

O workflow utiliza permissões somente de leitura, repositórios Git locais
e diretórios temporários isolados, removidos ao final da execução.
Não utiliza credenciais SSH para a sincronização, não instala skills no
ambiente do usuário e não realiza commits ou pushes.

Essa validação é independente da automação de sincronização do marketplace.

## Publicar e validar novas skills no marketplace

Além da cópia local, o projeto oferece um manifesto de plugin Codex em `.codex-plugin/plugin.json` e um catálogo em `.agents/plugins/marketplace.json`. O script Python existente **não instala skills no computador**; ele atualiza apenas a lista de skills no manifesto do plugin.

```bash
python3 -m unittest discover -s scripts -p 'test_sync_skills.py' -v
python3 scripts/sync_skills.py
python3 scripts/sync_skills.py --check
```

Uma GitHub Action registra automaticamente no manifesto os diretórios de skills criados, removidos ou renomeados em pushes para `develop`, conforme a configuração existente. Veja [MARKETPLACE.md](MARKETPLACE.md) para detalhes e permissões necessárias.

Para instalar ou atualizar o plugin, siga as [instruções via HTTPS](#instalar-e-atualizar-o-plugin-no-codex-via-https).

A atualização do marketplace e a sincronização das pastas locais são operações distintas. Registrar o marketplace **não significa** copiar automaticamente as skills para `~/.agents/skills/`. Evite instalar simultaneamente as mesmas skills pelos dois métodos caso isso cause duplicidade na descoberta.

## Fluxo recomendado

1. Criar ou atualizar a skill em sua pasta, incluindo `SKILL.md` e arquivos auxiliares.
2. Validar o manifesto com `python3 scripts/sync_skills.py --check`.
3. Executar os testes automatizados dos sincronizadores.
4. Fazer commit e push para `develop`.
5. Verificar o resultado da CI no Linux e no macOS.
6. Atualizar o marketplace do Codex **ou** executar `bash scripts/sync_codex_skills.sh --dry-run` seguido de `bash scripts/sync_codex_skills.sh --backup` na máquina de desenvolvimento.
7. Reiniciar a sessão do Codex para utilizar a versão atualizada.

## Referências

- [Documentação de skills e diretórios do Codex](https://developers.openai.com/api/reference/cli)
- [Documentação de plugins e marketplaces do Codex](https://developers.openai.com/plugins/build/plugins)
- [Configuração do marketplace deste projeto](MARKETPLACE.md)
