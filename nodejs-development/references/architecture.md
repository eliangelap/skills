# Arquitetura de referência

## Estrutura e responsabilidades

O padrão de referência é uma API NestJS modular, com TypeORM/Oracle, Redis, BullMQ e registries Inversify. A separação principal é:

- `src/@core/modules/<modulo>`: domínio, aplicação, infraestrutura e mocks.
- `src/@server/modules/<modulo>`: controllers NestJS, validação de entrada e documentação Swagger.
- `src/@worker/modules/<modulo>`: producers e consumers BullMQ, baseados nas classes comuns.
- `src/@orchestrator`: sincronização dos schedulers e fluxos batch.

Fluxo esperado: adaptador HTTP ou worker → caso de uso → contrato de gateway → adaptador de infraestrutura. O `AppModule` compõe os módulos, a configuração e os componentes globais; não mova regra de negócio para ele.

## Novo módulo de domínio

Use como molde um módulo equivalente no projeto-alvo, sem pressupor seu nome ou caminho. Organize somente as pastas necessárias:

```text
src/@core/modules/<modulo>/
  domain/{entity,gateway,value-object}/
  application/
  infra/
  mock/
```

Crie entidades TypeORM e DTOs no domínio, com nomes de tabela/coluna e decorators compatíveis com o banco e o módulo de referência. Defina interfaces de gateway antes de seus adaptadores. Faça cada caso de uso receber o contrato pelo construtor e expor `execute`.

Em `infra`, implemente apenas o gateway com `DataSource` ou a integração específica. Parsers, normalizações e validações de entrada, contrato ou negócio pertencem a `application`, nunca ao adaptador de infraestrutura. Quando forem responsabilidades autônomas, crie casos de uso separados, com contratos e testes próprios, e componha-os no fluxo que deles precisar. Com Inversify, crie símbolos exclusivos, registre os bindings e deixe o container instanciar casos de uso e gateways; exporte apenas os atalhos exigidos pelos consumidores e siga o lifecycle do módulo de referência. Com a injeção do Nest, use `@Injectable()`, registre providers no módulo e injete dependências no construtor; use tokens para interfaces conforme o projeto.

## Adaptadores

Controllers recebem parâmetros, aplicam os decorators e delegam ao caso de uso resolvido pelo mecanismo de injeção do projeto. Atualize o módulo NestJS, `AppModule`, documentação Swagger e permissões somente se o módulo equivalente o fizer.

Para trabalho assíncrono, derive producer e consumer das bases comuns. Preserve opções de retry/backoff, instrumentação e a configuração central de Redis. Para novos schedulers, atualize as definições declarativas do orquestrador, em vez de criar loops próprios.

Ao adicionar subscribers TypeORM, valide a necessidade e registre-os no `DatabaseService`. Mantenha cache, storage, observabilidade e OAuth como adaptadores de infraestrutura, usando os registries e fábricas existentes.

### Documentação dos controllers

A documentação Swagger/OpenAPI deve ficar em arquivo separado no mesmo diretório do controller (por exemplo, `documentation.ts` ou `<nome>.documentation.ts`). O controller apenas aplica decorators compostos ou referencia definições importadas; não declare schemas, descrições e respostas inline. Decorators simples de consumo e referência a DTO são permitidos. Preserve o contrato HTTP e siga a seção obrigatória do SKILL.md.

## Configuração e dados

Leia as variáveis em `.env.{NODE_ENV}` e a configuração de banco antes de alterar conexões. Não execute seeds, E2E ou filas contra infraestrutura real sem as variáveis e o ambiente adequados. Mudanças que dependam de PK/FK devem respeitar a ordem de seeds e suítes E2E documentada no projeto.

## Regras complementares de implementação

Aplique as regras abaixo ao código novo ou alterado, considerando as convenções do projeto e o contrato real. Confira a coerência das regras de negócio entre si e com os invariantes e fluxos existentes.

- Mantenha `@server` restrito a HTTP, DTOs e documentação: sem regras de negócio ou orquestração de três ou mais casos de uso no controller. Resolva casos de uso pelo mecanismo de injeção adotado, sem `new` nos consumidores. Com Inversify, atualize o registry e use `registry.acao.execute(...)` quando esse for o padrão; com Nest, injete o provider no construtor.
- Não importe `@server` ou `@worker` em `@core`. Evite dependência de `@nestjs/*` em `@core`, salvo quando necessária à integração de infraestrutura ou à injeção Nest adotada pelo projeto. Domínio não depende de aplicação ou infraestrutura; aplicação não faz IO direto. Gateways de banco implementam seu contrato de domínio. Prefira aliases aos imports profundos com `../../../`.
- Use nomes de classes, DTOs, gateways, services e casos de uso que descrevam o comportamento real. Em Oracle, siga os prefixos definidos pelo projeto para tabelas e UPPERCASE com underscore para colunas. Confira tipos, nomes e nulabilidade contra o DDL real.
- Entidades estendem a `BaseEntity` do projeto e usam `deletedAt` para soft delete; justifique eventual hard delete. Não gere UUID v7 manualmente em caso de uso. No mapeamento TypeORM, evite atributos conflitantes para a mesma coluna; FK e relação para a mesma coluna, `referencedColumnName` e autorreferências são padrões válidos quando coerentes com o schema.
- Em rotas protegidas use `@User()` e `@RequirePermission(...)` conforme o projeto, não `req.user`. Propague o contexto por `AsyncLocalStorage`, sem parâmetro `executionId`. Documente endpoints com os decorators Swagger do projeto.
- Use `observability.event(...)` em vez de `TelemetryClient` direto; logger Nest é adequado em middleware e guard, não em use case. Não use `console.log` em produção. Mensagens de erro devem ser claras, coerentes com a regra e o contrato, sem expor stack trace ao cliente.
- Para paginação, siga `TPagination` nos DTOs e `PaginationGenericUseCase` nos casos de uso de listagem. Ao compor consultas incrementalmente, use `andWhere`; respeite o limite Oracle de 999 itens em `IN`. Não habilite `synchronize: true`; alterações de schema exigem migration com nome no padrão do projeto.
- Workers usam `BaseProducer` e `BaseConsumer`, payload no envelope do projeto e `obs.ts` para propagação de contexto; registre-os somente em `background.module.ts`.
- Evite valores hardcoded em produção quando forem entradas ou configuração; mantenha segredos em variáveis de ambiente e não leia `process.env` diretamente em casos de uso. Não habilite debug ou logs verbosos em produção.
- Evite N+1, IO serial em loops e recálculos redundantes quando batch, prefetch, cache, agregação ou paralelização controlada forem adequados. Para medir progresso de buffers acumulados, incremente contador numérico e concatene apenas no resultado final.
- Não remova itens do mesmo array durante iteração de forma que elementos sejam pulados. Em salvamentos parciais, preserve composições e totais ausentes do payload. Em fluxos de scores, verifique resultados efetivamente persistidos ou computados, cobertura das modalidades e payload parcial antes de permitir salvamento; existência da modalidade não garante consistência. Valide parâmetros numéricos de query e rejeite itens vazios, `NaN` e valores inválidos.

## Limites de código e manutenção

- Arquivos novos ou alterados devem ter até 150 linhas; se crescerem por inflação, separe responsabilidades. Exceções: entidades, gateways HTTP, documentação, registries, constraints, migrations, seeds, `main.ts`, `@worker/config.ts`, testes e mocks.
- Funções e arrows devem ter até 40 linhas; extraia responsabilidades quando excederem. Exceções: registries, `main.ts`, `@worker/config.ts`, `common/infra/{mock,http,observability}.ts`, `documentation.decorator.ts` e scripts de migration.
- Evite recursão, `break` ou `continue` aninhados e mais de três níveis de aninhamento; prefira early return. Loops devem ter limite verificável; prefira `for...of`, use contador-guarda em `while` e não use `while(true)` sem saída documentada. Não crie arrays, objetos ou Maps dentro do loop para acumulação externa.
- Dê responsabilidade única a funções e nomes; valide entradas de funções exportadas no início e precondições e pós-condições de funções públicas quando aplicáveis. Não ignore falhas ou retornos relevantes de funções e Promises.
- Prefira `const`, escopo mínimo e variáveis com um único significado; não use `var`. Evite imports circulares e `import * as`, salvo exigência da biblioteca. Mantenha complexidade cognitiva até 15, evite literais repetidos e remova variáveis mortas.
