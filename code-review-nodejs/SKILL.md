---
name: code-review-nodejs
description: Revisar diffs e branches de projetos backend Node.js, especialmente APIs NestJS + TypeORM + Oracle do padrão do projeto. Use quando a usuária pedir code review de alterações locais, staged, branch atual ou MR em projetos TypeScript/NestJS/Express/Fastify, com foco em arquitetura, regras de danger, testes, segurança, regressão e consistência de contrato.
---

# Node Code Review

Revisar apenas o diff solicitado e priorizar bugs, regressoes, riscos e gaps de teste.

## Definir Escopo

1. Identificar o escopo da revisao.
   - Para review de branch, comparar a branch atual com a branch-base do repositorio.
   - Preferir `git diff origin/develop...HEAD` quando o repositorio usa `develop`.
   - Caso contrario, usar a base apropriada, como `origin/main...HEAD` ou `origin/master...HEAD`.
   - Para staged-only review, usar `git diff --cached`.
   - Para worktree review com alteracoes unstaged, usar `git diff HEAD`.
2. Ler os arquivos afetados e o contexto suficiente para entender comportamento e impacto.
3. Revisar corretude, regressao, riscos e cobertura de testes.
4. Verificar se as regras de negocio novas ou alteradas sao coerentes entre si, com o fluxo existente e com os invariantes esperados do dominio.
5. Responder em Portugues do Brasil, salvo pedido explicito em outro idioma.

## Integração com Design Patterns

Em todo code review, avalie a necessidade de analisar design patterns dentro do diff. Consulte obrigatoriamente a skill `design-patterns` em modo `--code` quando houver mudança de arquitetura, responsabilidades, abstrações, composição, acoplamento, integrações ou padrões existentes, ou sinais concretos de anti-patterns. Em diffs triviais sem impacto de design, dispense o carregamento do catálogo.

Localize a skill instalada pelo nome `design-patterns` (no layout deste repositório, [SKILL.md](../design-patterns/SKILL.md)). Leia seu SKILL.md e apenas as seções relevantes de suas referências. Se indisponível, informe a limitação e prossiga com as regras locais e conhecimento consolidado; não instale nem baixe dependências automaticamente.

1. Restrinja a análise ao diff solicitado; leia código não alterado somente como contexto necessário. Não converta o review em auditoria geral nem gere relatório separado em docs/review, salvo solicitação explícita.
2. Identifique padrões pelo comportamento, avalie adequação e compare alternativas mais simples; não trate ausência de um padrão como defeito por si só.
3. Registre finding apenas quando houver violação de regra obrigatória ou problema concreto introduzido/agravado pelo diff. Cite arquivo e linha, evidência, impacto, severidade, alternativa e teste pertinente. Oportunidades opcionais devem ser identificadas como sugestões, não bloqueios; dívida preexistente deve ser separada dos findings do diff.
4. Preserve o formato, a prioridade de bugs/regressões/segurança e as demais validações desta skill. Não altere código nem refatore em um review apenas por consultar design-patterns.

### Diretrizes específicas

- Avalie acoplamento entre controller/worker, casos de uso e gateways; DI e ciclo de vida; regras de negócio deslocadas; factories, estratégias e adaptadores redundantes; acesso a dados e abstrações de Repository; resiliência, filas e consistência. Não exija um padrão quando a solução existente é suficiente.
- As regras específicas de arquitetura, persistência ORM e segurança desta skill continuam obrigatórias. Não use recomendações genéricas de Repository para aceitar SQL direto proibido, nem DI para justificar container paralelo.
- Em retry, mensageria e processos distribuídos, procure evidências de efeitos duplicados, falhas parciais, idempotência, limites e tratamento de erros; solicite testes pertinentes ao risco.

## Preparar Runtime e Validar

Antes de executar testes ou qualquer script do repositório, identifique a versão de Node exigida em `.nvmrc`, `package.json` ou configuração equivalente e compare-a com `node --version`. Se a versão atual não atender ao requisito, carregue o NVM e execute `nvm install <versão>` se necessário, seguido de `nvm use <versão>`; confirme a versão ativa com `node --version`.

Execute os comandos de teste aplicáveis definidos em `package.json` após essa confirmação — ao menos a suíte unitária, e lint/E2E quando existirem e forem pertinentes ao diff. Não omita a execução por divergência de versão de Node: corrija o runtime com NVM primeiro. Registre no review os comandos executados, falhas encontradas e qualquer bloqueio externo que impeça uma validação.

## Aplicar Regras da API

Ao revisar um projeto backend NestJS do padrão do projeto, duplicar manualmente no diff as validações que costumam existir em `danger.js` e em `rules/`, mesmo que o pipeline possa já fazê-las.

Comentar toda violacao encontrada nas linhas alteradas.

### Validacoes automaticas de `rules/`

| Arquivo | Regra que deve ser validada no diff | Excecoes |
|---|---|---|
| `big-file.rule.ts` | Arquivo novo ou modificado com mais de 150 linhas deve ser comentado. Se o crescimento ocorreu por inflacao sem refatoracao, exigir split. | Permitido em `*.entity(.ies).ts`, `*.http.gateway.ts`, `*.documentation.ts`, `*.container.registry.ts`, `*.constraint.ts`, migrations, seeds, `main.ts`, `@worker/config.ts`, testes e mocks |
| `long-function.rule.ts` | Funcao ou arrow com mais de 40 linhas deve ser comentada e sugerir extracao. | Permitido em `*.container.registry.ts`, `main.ts`, `@worker/config.ts`, `common/infra/{mock,http,observability}.ts`, `documentation.decorator.ts`, scripts de migration |
| `any-param.rule.ts` | Qualquer `any` em parametro, retorno, generic, cast, variavel ou declaracao de biblioteca de codigo de producao deve ser comentado. | Permitido exclusivamente em testes e mocks. Fora desses contextos, exigir tipo/interface que modele o contrato ou, quando isso nao for possivel com seguranca, `unknown` com estreitamento antes do consumo. |
| `no-comment.rule.ts` | Qualquer comentario (`//` ou `/* */`) em `application/*.use.case.ts`, `domain/**/*.ts` e `infra/**/*.ts` deve ser comentado. | Permitido em `.container.registry.ts`, modulo `observability/` e comentario `/* eslint-disable */` justificado |
| `core-layer-spec.rule.ts` | Arquivo novo em `@core/<mod>/{application,domain,infra}/` sem spec em `__test__/` deve ser comentado. Spec vazia ou generica tambem deve ser comentada. | Nao exigir spec para mocks, `domain/gateway/*.gateway.ts` que contenham apenas interfaces (sem dispensar testes de contrato tipados exigidos pelo projeto), enums em `*.entities.ts` sem comportamento testável, `key.ts` e modulo `common/` |

Nao tratar `Dangerfile.ts` e `types.ts` como regras proprias.

## Validar Arquitetura e Camadas

Aplicar a regra de ouro: zero logica de negocio em `@server`. Controller deve ser uma fachada HTTP fina.

### Camadas

| Camada | Path | Responsabilidade |
|---|---|---|
| `@server` | `src/@server/modules/<dom>/` | HTTP apenas: controller, Swagger e validacao de DTO |
| `@core` | `src/@core/modules/<dom>/` | Logica de negocio: entities, use cases e gateways |
| `@worker` | `src/@worker/modules/<dom>/` | Bull MQ: producers e consumers assincronos |
| `@orchestrator` | `src/@orchestrator/` | Agendamento e cron |

### Estrutura esperada de `@core/modules/<dom>/`

```text
application/<acao>.use.case.ts
domain/entity/<name>.entity.ts
domain/entity/<name>.entities.ts
domain/gateway/<name>.gateway.ts
infra/<name>.db.gateway.ts
infra/<name>.container.registry.ts
__test__/*.spec.ts
```

### Dependencias entre camadas

Comentar as seguintes violacoes:

- `@server/**` instanciando use case com `new` em vez de importar do `container.registry`.
- `@core/**` importando de `@server`, `@worker` ou `@nestjs/*`, salvo necessidade estrita em `infra/`.
- `application/<x>.use.case.ts` fazendo IO direto de HTTP, banco, Redis ou Bull em vez de delegar para gateway via DI.
- `domain/**` importando de `application/` ou `infra/`.
- `infra/<x>.db.gateway.ts` sem implementar a interface `I<Name>Gateway` de `domain/`.
- Qualquer regra de negócio em `infra/**`, inclusive decisões condicionais que definam resultado de negócio. A infraestrutura só adapta integrações, persiste ou transporta dados. Exigir que a regra seja movida para `application/` e implementada em um caso de uso, com contrato e testes próprios; quando for responsabilidade distinta, exigir um caso de uso separado, composto explicitamente pelo fluxo principal. Parsers, normalizações e validações também pertencem a `application/`.
- Em gateways, manipulação de dados de domínio (parsing, normalização, filtro, agregação ou transformação orientada à regra), regras de negócio e tratamento, criação ou tradução de mensagens de erro. Exigir que esses comportamentos sejam movidos para `application/`; o gateway deve apenas adaptar a integração e propagar a falha técnica conforme o contrato.
- Imports profundos com `../../../` quando path aliases deveriam ser usados.

## Validar separação obrigatória da documentação dos controllers

- Exija arquivo de documentação Swagger/OpenAPI separado no mesmo diretório do controller, preferencialmente `documentation.ts` ou `<nome>.documentation.ts`, conforme a convenção existente.
- Rejeite schemas inline, propriedades aninhadas, campos obrigatórios, descrições de operações e definições de respostas/erros declarados diretamente no controller, inclusive em `@ApiOperation` e `@ApiResponse`.
- Aceite decorators compostos, como `@ProcessingDocumentation.publish()`, ou referências importadas, como `@Decorator.documentation(Docs.findUnitStructures.summary, Docs.findUnitStructures.description, Docs.findUnitStructures.responses)`. Aceite `@ApiConsumes` e `@ApiBody` simples, sem schema inline.
- Verifique a fidelidade da documentação ao contrato real e a preservação das rotas, status HTTP, autenticação, filtros e validação. Exija spec correspondente ao arquivo de documentação, com validação dos metadados e contratos observáveis.
- Classifique violações introduzidas ou agravadas pelo diff como findings bloqueantes, com evidência e linha alterada; exija extração da documentação sem mudar o comportamento. Separe dívida preexistente não alterada dos findings bloqueantes.

## Validar Container Registry

Confirmar que cada modulo `@core/<dom>` exporta use cases pre-instanciados em `<dom>.container.registry.ts`.

Comentar quando houver:

- Novo use case sem atualizacao do registry.
- Controller instanciando use case manualmente com `new`.
- Chamada fora do padrao `registry.acao.execute(...)`.

## Validar Naming e Contratos

- Verificar obrigatoriamente os sufixos dos arquivos novos ou alterados: DTOs (inclusive classes decoradas), enums e contratos de interfaces, exceto interfaces de gateway, devem estar em `*.entities.ts`; interfaces de gateway devem estar exclusivamente em `*.gateway.ts`; entidades mapeadas no ORM devem estar exclusivamente em `*.entity.ts`, uma por arquivo. Comentar desvios, incluindo interfaces de gateway em `*.entities.ts`. Adaptadores concretos de gateway mantêm seus sufixos existentes, como `*.db.gateway.ts` e `*.http.gateway.ts`. Não exigir renomeações em massa de arquivos fora do escopo do diff; reportar convenções legadas como dívida preexistente.

- Exigir que todo alias `type` novo ou alterado comece com `T`, toda `interface` nova ou alterada comece com `I` e todo `enum` novo ou alterado comece com `E`, sempre seguidos de PascalCase. Exemplos válidos: `type TCreateOrderInput`, `interface IOrderGateway` e `enum EOrderStatus`. Comentar cada declaração do diff que não cumprir a convenção, inclusive contratos, DTOs, props e tipos auxiliares.
- Arquivos de use case em kebab-case e classe derivada exatamente do arquivo: remova `.use.case.ts`, converta os segmentos para PascalCase e acrescente `UseCase` (`get-status.use.case.ts` → `GetStatusUseCase`).
- Verificar se nomes de classes, DTOs, gateways, services e use cases correspondem fielmente a funcionalidade real implementada.
- Quando uma classe nova ou alterada tiver nome impreciso, generico ou enganoso para o comportamento presente no diff, comentar e sugerir um nome mais aderente.
- Tabelas Oracle devem seguir os prefixos definidos pelo projeto.
- Colunas Oracle em UPPERCASE com underscore.

## Validar Entities

- Comentar quando duas ou mais entidades de ORM forem declaradas no mesmo arquivo. Exigir um arquivo `*.entity.ts` por entidade; por exemplo, `PESSOA` e `ENDERECO` devem ficar em `people.entity.ts` e `address.entity.ts`, respectivamente.
- Exigir extensao de `BaseEntity` do projeto.
- Tratar soft delete por `deletedAt`; comentar hard delete sem justificativa.
- Nunca aceitar geracao manual de UUID v7 em use case.

### Nao comentar como bug

Nao apontar como erro os seguintes padroes idiomaticos de TypeORM usados no mapeamento Oracle:

- FK como `@Column` e relacao `@ManyToOne` ou `@OneToOne` para a mesma coluna.
- Mesma coluna fisica em `@JoinColumn({ name })` e outro atributo de FK.
- `@JoinColumn` com `referencedColumnName`.
- Self-reference via `@ManyToOne` ou `@OneToMany`.

### Comentar como bug em entidade

- `@Column` sem `name` quando a coluna Oracle nao bate com camelCase.
- Tipo divergente do mapeamento Oracle, como `varchar` em vez de `varchar2`.
- Falta de `nullable: true` quando o DDL real aceita `NULL`.
- Entidade sem `BaseEntity`.
- Duplicacao literal da mesma coluna em dois atributos conflitantes.

## Validar Excecoes, Auth e Observabilidade

- Vetar `throw new Error('...')` em producao quando houver excecoes de dominio apropriadas.
- Apontar `catch (error)` quando `error` nao for usado no bloco. Nessa situacao, exigir `catch { ... }`; declarar a variavel somente quando ela for necessaria, por exemplo, para preservar a causa, registrar contexto ou converter a exception.
- Ao encontrar acesso a propriedade, método ou índice após chamada cujo retorno possa ser `null` ou `undefined`, comentar a ausência de guarda com optional chaining (`?.`), pois ela pode causar `TypeError: Cannot read properties of null`.
- Não exigir `?.` cegamente: avaliar o contrato do fluxo. Quando a lógica não puder continuar sem o objeto, exigir uma validação/guarda explícita que interrompa o processamento com a exception de domínio ou do projeto apropriada; optional chaining que apenas propaga `undefined` nesse caso é bug.
- Verificar coerencia, clareza e padronizacao das mensagens de erro; comentar mensagens ambiguas, genericas, contraditorias com a regra de negocio ou desalinhadas com o contrato da API.
- Exigir `@User()` em controller em vez de `req.user`.
- Exigir `@RequirePermission(...)` em rotas protegidas.
- Vetar parametro `executionId`; o contexto deve vir de `AsyncLocalStorage`.
- Vetar `console.log` em producao.
- Preferir `observability.event(...)` a `TelemetryClient` direto.
- Comentar registros de observabilidade com mensagem ou evento genérico, como `erro ao processar`, que não identifiquem a operação nem tragam contexto técnico seguro para diagnóstico. Exigir operação, identificador técnico não sensível quando aplicável, código/categoria e causa do erro.
- Comentar `catch` que apenas registra na observabilidade e permite a continuação silenciosa do fluxo. O erro deve ser propagado ou convertido conforme o contrato após o registro; observabilidade não é tratamento de erro.
- Aceitar logger do NestJS em middlewares e guards, nao em use cases.

## Revisar persistência com ORM e SQL Injection

Ao revisar persistência alterada, verifique a hierarquia obrigatória: Repository e operadores nativos primeiro; QueryBuilder apenas quando necessário e tecnicamente justificado; SQL direto somente com autorização explícita e justificativa técnica, mesmo parametrizado. Verifique reutilização de Repositories e métodos, acesso pelo Gateway, infraestrutura isolada de domínio/aplicação e Repository vinculado à transação. Os métodos incluem `find`, `findOne`, `findBy`, `findOneBy`, `exists`, `count`, `save`, `insert`, `update`, `delete`, `upsert`; operadores incluem `In`, `Between`, `MoreThan`, `MoreThanOrEqual`, `LessThan`, `LessThanOrEqual`, `Like`, `IsNull` e `Not`.

Exija bind parameters para valores dinâmicos no QueryBuilder, validação das entradas, tratamento de arrays vazios e proteção contra filtros omitidos por `null` ou `undefined`. Identificadores, tabelas, colunas, operadores e direções dinâmicos exigem allowlist. Não aceite concatenação ou interpolação de valores externos em SQL nem `Raw()` como contorno. Execução direta inclui `repository.query()`, `dataSource.query()`, `manager.query()`, `queryRunner.query()`, `entityManager.query()`, `dataSource.sql()`, `manager.sql()` e equivalentes do ORM ou driver. `getRawMany()` como formato de retorno do QueryBuilder é permitido.

Classifique os achados conforme a gravidade abaixo, restringindo comentários a linhas do diff e identificando evidências e impacto:

| Violação | Severidade |
|---|---|
| SQL Injection, concatenação ou interpolação de valores externos em SQL, QueryBuilder sem parametrização de valores externos, identificadores externos sem allowlist | Crítica |
| SQL direto sem autorização; uso indevido de `Raw()` | Alta |
| QueryBuilder quando Repository é suficiente; duplicação de persistência; N+1 | Média |
| Ausência de justificativa técnica para QueryBuilder | Baixa |

Em código legado alterado, avalie substituição de SQL direto dentro do escopo e preservação de regras, filtros, ordenação, agrupamentos, cardinalidade, paginação e transações; reporte ocorrências relevantes sem exigir refatoração fora do diff. Avalie N+1, relações e campos desnecessários, filtros em memória, paginação, lote, índices, consultas múltiplas evitáveis e, quando possível, plano de execução de consultas complexas ou críticas. Não exija evitar QueryBuilder à custa de desempenho.

Exija testes de persistência alterada para entradas válidas e inválidas, caracteres especiais, tentativas de injeção e tratamento de entradas maliciosas como dados; cubra opcionais, nulos, indefinidos, arrays vazios e filtros/ordenações dinâmicos quando aplicáveis, inclusive a preservação de filtros. Exija integração quando necessária para verificar o comportamento real do banco. Aponte limitações e riscos de segurança, manutenção e desempenho, sem implementar correções durante o review.

## Validar Paginacao, Banco e Workers

- DTOs de paginacao devem estender `TPagination`.
- Use cases de listagem devem estender ou usar `PaginationGenericUseCase`.
- Gateways devem usar `andWhere`, nunca `where`, ao compor query incremental.
- Considerar o limite Oracle de 999 itens em clausula `IN`.
- Vetar `synchronize: true` em DataSource.
- Exigir migration para mudanca de schema.
- Confirmar nome de migration no padrao do projeto.
- Comentar migrations que agrupem alterações independentes. Cada migration deve estar em arquivo próprio; só aceitar operações agrupadas quando alterarem a mesma tabela ou precisarem compor uma única transação inseparável.
- Exigir producers derivados de `BaseProducer` e consumers de `BaseConsumer`.
- Exigir payload no envelope pattern do projeto.
- Exigir `obs.ts` para context propagation.
- Exigir registro de workers apenas em `background.module.ts`.

## Validar Anti-Patterns

- Trate ternários encadeados ou aninhados com múltiplas condições introduzidos ou agravados pelo diff como erro bloqueante e exija sua extração para uma estrutura independente, como `if`/`else`, `switch` ou função nomeada, preservando o comportamento. Ternário simples com apenas uma condição é permitido. Registre ocorrências preexistentes fora do diff separadamente, sem atribuí-las à alteração revisada.

Comentar quando encontrar:

- Valores hardcoded no codigo de producao. Exigir que o valor seja recebido por parametro ou configurado por variavel de ambiente, conforme o contexto.
- Use case com mais de uma responsabilidade clara.
- Use case lendo `process.env` direto.
- Use case com `try/catch` que engole erro sem rethrow ou log estruturado.
- Controller com logica de orquestracao fazendo tres ou mais chamadas a use cases.
- Domain entity com metodo de negocio fazendo IO.
- Consultas ao banco dentro de loop quando houver alternativa de carga em lote, prefetch, agregacao ou reestruturacao do fluxo.
- Requisicoes HTTP dentro de loop quando houver alternativa de batch, paralelizacao controlada, cache ou reorganizacao da integracao.
- Loops que recompõem buffers ou chunks já acumulados apenas para medir o progresso, como `Buffer.concat(blocks).length` na condição. Quando o bloco tem tamanho conhecido, exigir contador numérico incrementado a cada inclusão e deixar a concatenação para o resultado final.
- Blocos com excesso de logica aninhada, especialmente muitos `if` dentro de `if`, quando early return, extracao de funcao ou tabela de decisao simplificariam o fluxo.
- Imports circulares entre modulos.
- Endpoint sem decorator de documentacao Swagger do projeto.

## Validar Regressoes Conhecidas

Em reviews futuros, procurar explicitamente estes cenarios quando o diff tocar fluxos parecidos:

- Loops que removem itens do mesmo array durante a iteracao, como `forEach(... splice(...))`. Tratar como bug, porque pode pular elementos consecutivos; exigir `filter`, nova colecao ou iteracao segura.
- Saves parciais que zeram ou sobrescrevem dados persistidos de composicoes ausentes do payload. Em fluxo parcial, comentar qualquer logica que altere modalidades ou totais de registros nao enviados pela requisicao.
- Regras de `matchesFinished`, `saveIsPermitted` ou equivalentes que liberam salvamento com resultado consolidado vazio. Quando nao houver scores persistidos nem computados, o review deve questionar permissao de salvar.
- Parse manual de query params numericos com `split(',').map(Number)` ou equivalente sem validacao. Comentar propagacao de `NaN`, `0` oriundo de item vazio ou valores invalidos; exigir sanitizacao ou pipe de validacao.
- Merges de scores persistidos/computados que tratam modalidade existente como sinal automatico de consistencia. Verificar se a regra considera ausencia de resultado total, payload parcial e cobertura real das modalidades esperadas.

## Validar Boas Praticas Gerais

Aplicar estas regras ao codigo novo presente no diff:

| # | Regra | Como aplicar |
|---|---|---|
| 1 | Sem recursao; sem `break` ou `continue` aninhados; maximo de 3 niveis de aninhamento; preferir early return | Apontar blocos novos com nesting excessivo |
| 2 | Loops com limite verificavel; preferir `for...of`; `while` exige contador-guarda; nunca `while(true)` sem saida documentada | Apontar `while` sem limite claro |
| 3 | Nao criar arrays, objetos ou Maps dentro de loop para acumulacao externa | Apontar inicializacao indevida dentro do loop |
| 4 | Funcao com responsabilidade unica; nome nao deve sugerir duas acoes | Apontar nomes como `validateAndSave` |
| 5 | Minimo de duas guardas por funcao publica: pre-condicao e pos-condicao quando aplicavel | Apontar funcao publica nova sem validacao de input |
| 6 | Variavel no menor escopo possivel; preferir `const`; nunca `var`; nao reutilizar variavel para significados diferentes | Apontar `let` desnecessario e reuso semantico |
| 7 | Validar parametros na primeira linha de funcoes exportadas; nao ignorar retorno de Promise ou funcao que pode falhar | Apontar chamada sem checagem de falha quando relevante |
| 8 | Sem `any` em codigo de producao; permitir exclusivamente em testes e mocks. Sem `import * as` salvo exigencia da lib; consolidar em uma unica declaracao todos os imports do mesmo arquivo e usar `type` nos especificadores quando aplicavel | Fora de testes e mocks, apontar `as any`, `: any`, `any[]`, `Promise<any>` e demais usos. Exigir tipo/interface adequado ou, quando o contrato nao puder ser definido com seguranca, `unknown` com estreitamento antes do consumo; nao aceitar desabilitacao de TypeScript ou lint como contorno. |
| 9 | `async` com tratamento explicito ou propagacao intencional; nunca `catch` vazio ou so com `console.log`; usar erros de dominio com `status` ou `code` | Apontar swallow de erro e `throw new Error` |
| 10 | Respeitar Sonar: complexidade cognitiva <= 15, evitar string literal repetida e remover variaveis mortas. Funcoes nao podem ter mais de 7 parametros; acima de 4, preferir um objeto tipado de entrada | Apontar funcoes novas com 8 ou mais parametros. Em funcoes novas com 5 a 7 parametros, solicitar objeto tipado quando isso melhorar a clareza e a evolucao do contrato |
| 11 | Nao expor stack trace ao cliente; sanitizar input; secret/token via env; rota protegida valida auth/autz; sem `debug=true` ou logs verbosos em producao | Apontar credenciais hardcoded e falta de protecao |
| 12 | Nao introduzir padroes com custo de performance evitavel em fluxos quentes, especialmente N+1, IO serial dentro de loop e recalculo redundante | Sugerir batching, joins, preload, cache, agregacao ou reorganizacao do fluxo |

## Validar Testes

- Verificar cobertura adequada de unidade e integracao.
- Apontar asserts ausentes, edge cases nao cobertos e expectativas desatualizadas.
- Se teste falhar, distinguir regressao real de teste desatualizado.
- Comentar ausencia de spec quando a regra do projeto exigir.
- Incluir no resultado o efeito da execução real dos testes; análise estática não substitui essa validação.

## Formatar a Resposta

Responder em formato review-first:

1. Listar findings primeiro, em ordem de severidade, com referencias de arquivo quando possivel.
2. Listar perguntas em aberto ou premissas em seguida.
3. Encerrar com um resumo breve apenas se isso adicionar valor.

Se nenhum problema for encontrado, dizer isso explicitamente e registrar risco residual ou gap de teste.

## Comandos Uteis

- `git status --short`
- `git diff --cached`
- `git diff HEAD`
- `git diff origin/develop...HEAD`
- `git diff origin/main...HEAD`
- `git log --oneline --decorate -5`

Antes de qualquer commit, executar o comando de lint do projeto com correcao automatica (`yarn lint --fix` ou o equivalente definido pelo repositorio) e revisar as alteracoes produzidas antes do stage.

## Foco Final

Revisar o diff, nao o repositorio inteiro.

- Comentar apenas sobre linhas que aparecem no diff.
- Se mencionar identificadores nao alterados, deixar claro que sao apenas contexto.
- Duplicar as validacoes das rules do projeto como defesa em profundidade.
- Adicionar violacoes semanticas que regex ou automacoes nao detectam.
