Leia as skills e instructions em .codex

## Segurança e privacidade do repositório

Este repositório deve permanecer adequado para publicação pública, independentemente da sua visibilidade atual. Todas as skills e seus arquivos
complementares devem ser genéricos, portáveis e livres de
informações pessoais, corporativas ou confidenciais.

### Informações proibidas

- Credenciais, senhas, tokens, API Keys e certificados.
- Nomes de empresas, clientes e projetos internos.
- URLs, endpoints, hosts e endereços IP internos.
- Nomes de schemas e tabelas corporativas.
- Prefixos exclusivos de objetos de banco de dados.
- Caminhos absolutos contendo nomes de usuários.
- CPF, CNPJ, e-mails e outros identificadores pessoais.
- Dados reais de produção, incluindo valores, quantidades,
  identificadores e datas de operações.
- Regras de negócio confidenciais.
- Descrições de vulnerabilidades de sistemas internos.
- Detalhes confidenciais de infraestrutura.

### Diretrizes obrigatórias

1. Utilize exclusivamente dados fictícios em exemplos.
2. Use placeholders para informações específicas de projetos.
3. Não copie documentação de projetos internos para as skills.
4. Oriente o executor a descobrir as convenções existentes
   no projeto em que estiver trabalhando.
5. Mantenha regras corporativas específicas em instruções
   privadas, fora deste repositório.
6. Antes de qualquer commit ou push, revise os arquivos
   alterados em busca de informações sensíveis.
7. Execute ferramentas de detecção de segredos quando
   disponíveis.
8. Caso encontre uma informação potencialmente sensível,
   interrompa sua publicação até que ela seja sanitizada.
9. Não considere a ausência de credenciais como evidência
   suficiente de que um arquivo pode ser publicado.

## Orientações

### Exceção de branch protegida neste repositório

Neste repositório, é permitido criar commits e executar push na branch `develop`. Essa exceção vale somente para este repositório e não autoriza operações em branches protegidas de outros repositórios. As branches `main` e `master` continuam protegidas.

Sempre que alterar qualquer arquivo deste repositório, execute o fluxo completo de versionamento antes de encerrar a tarefa:
- revisar o estado do git
- fazer `git add` dos arquivos pertinentes
- criar `git commit` com mensagem coerente
- executar `git push` para o remoto configurado
- não é necessário alterar a versão no momento do commit, salvo se solicitado pelo usuário.

Não deixar alterações locais neste repositório sem commit e push, salvo se a usuária pedir explicitamente para não versionar ou não enviar ao GitHub.
