---
name: nodejs-development
description: Desenvolver, corrigir, refatorar e testar APIs Node.js/NestJS no padrão do projeto, especialmente projetos com TypeORM, Oracle, Inversify, Redis e BullMQ. Use ao implementar módulos ou endpoints, casos de uso, gateways, registries, workers, integrações e testes em APIs do projeto estruturadas em `@core`, `@server` e `@worker`.
---

# Desenvolvimento Node.js

Desenvolva mudanças aderentes à arquitetura existente. Antes de editar, inspecione `package.json`, o módulo mais semelhante e os arquivos de configuração afetados; não aplique exemplos desta skill literalmente quando divergirem do código atual.

## Fluxo

1. Delimite a camada e os efeitos da demanda: domínio, aplicação, infraestrutura, HTTP, worker, orquestração, dados ou configuração.
2. Em código pré-existente, antes de alterar lógica já existente, pergunte à usuária se essa lógica pode ser melhorada. Se ela autorizar, elabore antes da implementação um plano de alteração com objetivo, comportamento atual e proposto, camadas, casos de uso, contratos e testes afetados. Sem essa autorização, limite-se à mudança necessária e preserve a lógica existente fora do escopo.
3. Antes de instalar dependências, testar ou executar scripts, identifique a versão de Node exigida pelo projeto em `.nvmrc`, `package.json` ou configuração equivalente e compare-a com `node --version`. Quando a versão atual não atender ao requisito, carregue o NVM e execute `nvm install <versão>` se necessário, seguido de `nvm use <versão>`; confirme a versão ativa com `node --version`. Execute os testes somente depois dessa confirmação, para que a validação não seja omitida por incompatibilidade de runtime.
4. Use como referência um módulo existente do projeto-alvo com responsabilidade e estrutura semelhantes. Descubra o caminho no próprio repositório.
5. Preserve a direção das dependências: controller/worker → caso de uso → gateway/contrato → adaptador. Não coloque regras de negócio em controller, worker ou gateway.
6. Trabalhe em TDD: escreva o spec, execute-o para confirmar a falha, implemente o mínimo necessário e execute-o novamente. Ao criar ou ampliar testes em `@core`, inventarie todos os artefatos executáveis do escopo e crie ou complete specs para cada um, sem limitar a cobertura aos casos de uso; inclua obrigatoriamente o diretório `domain`. Crie obrigatoriamente testes de contrato tipados para cada interface em `domain/gateway`, verificando assinaturas, parâmetros e retornos esperados pelos consumidores. Não crie specs para arquivos de `mock/`: eles fornecem dados e dublês aos testes. Mantenha `describe` e `it` em inglês; mantenha mensagens de negócio em português.
7. Valide apenas no escopo necessário durante a implementação e finalize com `yarn lint`, `yarn test` e, para mudanças HTTP, dados ou integração, `yarn test:e2e`. Antes de qualquer commit, execute o comando de lint do projeto com correção automática (`yarn lint --fix` ou o equivalente definido pelo repositório) e revise as alterações produzidas antes do stage. Execute os comandos na versão de Node confirmada no passo 3; se algum não puder ser executado, informe o motivo e a falha observada, sem apresentá-lo como validado. Informe limitações de ambiente (Oracle, Redis, credenciais ou serviços externos) sem ocultá-las.

## Integração com Design Patterns

Consulte obrigatoriamente a skill `design-patterns` em modo `--select` antes de decidir sobre criação ou reestruturação de módulos, refatorações estruturais, variações de regras, integrações, composição, redução de acoplamento ou novas abstrações. Use `--design` quando a demanda for validar uma especificação antes da implementação. Para ajustes triviais sem decisão de design, não carregue o catálogo desnecessariamente.

Localize a skill instalada pelo nome `design-patterns` (no layout deste repositório, [SKILL.md](../design-patterns/SKILL.md)). Leia seu SKILL.md e apenas as seções relevantes de suas referências. Se indisponível, informe a limitação e prossiga com as regras locais e conhecimento consolidado; não instale nem baixe dependências automaticamente.

1. Inspecione a arquitetura, os padrões e os contratos existentes no escopo da demanda.
2. Identifique o problema concreto e compare o padrão candidato com a solução atual e uma alternativa simples sem novo padrão.
3. Registre no planejamento a decisão, motivo, trade-offs, responsabilidades, contratos e testes afetados. Se não houver benefício demonstrável, mantenha a solução existente.
4. Implemente apenas o escopo autorizado, seguindo esta skill e TDD. A consulta de design não autoriza refatorações adicionais, alteração de contratos ou dependências.
5. Valide comportamento, variantes, regressões e falhas pertinentes ao padrão escolhido.

### Diretrizes específicas

- Avalie Strategy/State para variações reais de comportamento; Adapter para integrações; Factory/Builder para criação variável; Repository para persistência; DI para composição; Retry, Circuit Breaker e padrões de mensageria para falhas e fluxos distribuídos. São candidatos, não exigências.
- Prefira providers, módulos, interceptors e mecanismos de DI já adotados; não crie Singleton manual, container paralelo ou wrappers redundantes. Preserve controller/worker → caso de uso → contrato → adaptador e as regras de negócio em application.
- Em persistência, prevalece [persistencia-orm.md](references/persistencia-orm.md): Repository primeiro, QueryBuilder justificado e parametrizado, SQL direto somente com autorização explícita. Em resiliência, avalie idempotência, limites de retry, duplicatas, consistência e falhas parciais.

## Seleção de referência

- Para qualquer implementação, leia as regras complementares e limites de código em [architecture.md](references/architecture.md), aplicando as seções específicas ao escopo alterado.
- Para estruturar ou expandir módulo em `@core`, leia [architecture.md](references/architecture.md).
- Para implementar ou modificar persistência com ORM, leia e aplique [persistencia-orm.md](references/persistencia-orm.md): priorize Repository, justifique QueryBuilder e não execute SQL direto sem autorização explícita.
- Para criar ou revisar testes, leia [testing.md](references/testing.md). Em demandas de cobertura de `@core`, siga o inventário integral dessa referência, incluindo `domain`.
- Para jobs, filas ou fluxos agendados, leia a seção correspondente de [architecture.md](references/architecture.md) e compare com as bases comuns já existentes.
- Para E2E com dependências de dados, localize e consulte o plano de testes E2E no repositório-alvo antes de alterar a ordem, os seeds ou as fixtures.

## Regras de implementação

- Permita ternário simples com apenas uma condição. Não use ternários encadeados ou aninhados para múltiplas condições; extraia a decisão para uma estrutura independente, como `if`/`else`, `switch` ou função nomeada, preservando o comportamento.

- Modele entidades, value objects, DTOs e contratos no domínio; use `class-validator` e Swagger conforme os pares existentes.
- Use obrigatoriamente o sufixo `*.entities.ts` para DTOs (inclusive classes decoradas), enums e contratos de interfaces, exceto interfaces de gateway. Declare interfaces de gateway exclusivamente em `*.gateway.ts`, por exemplo, `order.gateway.ts`. Reserve `*.entity.ts` exclusivamente para entidades mapeadas no ORM, com uma entidade por arquivo. Não utilize `*.dto.ts`, `*.enum.ts`, `*.interface.ts` ou `*.contract.ts` para essas declarações. Os adaptadores concretos de gateway mantêm seus sufixos existentes, como `*.db.gateway.ts` e `*.http.gateway.ts`. Aplique a convenção a arquivos novos e alterados, atualizando imports e referências afetadas, sem renomeações em massa fora do escopo.
- Declare cada entidade de ORM em seu próprio arquivo `*.entity.ts`; não agrupe entidades no mesmo arquivo. Por exemplo, `PESSOA` e `ENDERECO` devem ficar, respectivamente, em `people.entity.ts` e `address.entity.ts`.
- Crie cada migration em arquivo próprio. Só agrupe operações no mesmo arquivo quando elas alterarem a mesma tabela ou precisarem compor uma única transação inseparável; não combine alterações independentes de tabelas ou transações distintas.
- Não adicione comentários explicativos no meio do código. Prefira nomes, funções e estruturas autoexplicativas; mantenha apenas comentários exigidos por ferramentas, licenças ou convenções do projeto.
- Faça os casos de uso dependerem de interfaces de gateway, e deixe TypeORM, Oracle, Redis, Azure e APIs externas na infraestrutura. A infraestrutura limita-se a adaptar integrações e a persistir ou transportar dados; regras de negócio nela são proibidas, inclusive decisões condicionais que definam resultado de negócio. Em gateways, não implemente manipulação de dados de domínio (parsing, normalização, filtro, agregação ou transformação orientada à regra), regras de negócio nem tratamento, criação ou tradução de mensagens de erro. Essas responsabilidades pertencem à `application`; o gateway apenas propaga a falha técnica conforme o contrato.
- Coloque parsers, validações e normalizações na camada `application`. Toda regra de negócio deve ser implementada em um caso de uso dessa camada, com contrato e testes próprios. Quando for uma responsabilidade distinta do fluxo principal, crie um caso de uso separado e faça o caso de uso chamador compô-lo explicitamente.
- Identifique e siga a injeção de dependências padrão do projeto. Com Inversify, registre casos de uso e gateways com símbolos únicos e deixe o container instanciá-los; exponha somente os casos de uso necessários ao adaptador chamador. Com injeção do Nest, marque os providers com `@Injectable()`, registre-os nos módulos e injete-os pelos construtores, usando tokens para interfaces quando necessário. Não instancie casos de uso ou gateways manualmente no código de produção fora do mecanismo de composição do projeto; testes podem instanciá-los com dublês.
- Ao criar um caso de uso, derive o nome da classe exatamente do nome do arquivo: remova `.use.case.ts`, converta cada segmento kebab-case para PascalCase e acrescente `UseCase`. Exemplo: `get-status.use.case.ts` deve exportar `GetStatusUseCase`.
- Nomeie toda declaração TypeScript nova ou alterada com o prefixo do seu tipo: aliases `type` começam com `T`, `interface` com `I` e `enum` com `E`, seguidos de PascalCase. Exemplos: `type TCreateOrderInput`, `interface IOrderGateway` e `enum EOrderStatus`. Aplique a regra também a contratos, DTOs, props e tipos auxiliares.
- Reutilize factories de `mock/`; para mocks TypeScript, prefira `satisfies`, `jest.MockedFunction` ou tipos nativos do Jest. Não use casts inseguros para silenciar incompatibilidades.
- Não use nem introduza `any` em código de produção, inclusive em genéricos, retornos, casts ou declarações de bibliotecas. O uso fica permitido exclusivamente em testes e mocks. No código de produção, modele o contrato com um tipo ou interface apropriado; quando a forma do dado não puder ser definida com segurança, use `unknown` e faça o estreitamento necessário antes do consumo. Não desabilite regras de TypeScript ou lint para contornar essa exigência.
- Não crie funções com mais de sete parâmetros. Quando a função precisar de mais de quatro parâmetros, prefira receber um objeto tipado que nomeie e valide os dados de entrada; mantenha parâmetros posicionais apenas quando tornarem a chamada mais clara.
- Nunca trate erros com `throw new error` ou `throw new Error`. Prefira as classes de exception já definidas pelo projeto; em aplicações NestJS, use as exceptions fornecidas pelo Nest quando não houver uma exception de domínio ou de projeto adequada.
- Em `catch`, omita a variável quando ela não for usada: prefira `catch { ... }`. Declare `catch (error)` somente quando ela for necessária, por exemplo, para preservar a causa, registrar contexto ou converter a exception.
- Ao registrar falhas na observabilidade, use mensagem ou evento específico da operação e atributos que permitam diagnóstico, como operação, identificador técnico não sensível, código/categoria do erro e causa. Não registre mensagens genéricas como `erro ao processar`; a observabilidade não substitui tratamento explícito: após registrar, propague ou converta o erro conforme o contrato do fluxo. Nunca capture uma exceção apenas para registrá-la e continuar silenciosamente.
- Use imports, nomes, caminhos e convenções já vigentes no projeto. Não acrescente dependências nem padrões paralelos sem necessidade comprovada.
- Nunca faça múltiplas declarações de `import` para o mesmo arquivo. Agrupe todos os símbolos necessários em uma única declaração, usando `type` nos especificadores quando aplicável.
- Ao consumir o retorno de uma função que possa ser `null` ou `undefined`, proteja o acesso às propriedades, métodos ou índices com optional chaining (`resultado?.propriedade`). Antes de adotá-lo, avalie o contrato do fluxo: quando a ausência do objeto impedir a continuação correta da lógica, faça uma guarda explícita e encerre o fluxo com a exception de domínio/projeto apropriada, em vez de propagar `undefined` silenciosamente.

## Separação obrigatória da documentação dos controllers

- Mantenha a documentação do contrato Swagger/OpenAPI em arquivo separado no mesmo diretório do controller, preferencialmente `documentation.ts` ou `<nome>.documentation.ts`, conforme a convenção existente.
- Não declare no controller schemas inline, propriedades aninhadas, campos obrigatórios, descrições de operações ou definições de respostas e erros em `@ApiOperation`, `@ApiResponse` ou equivalentes. Aplique decorators compostos ou referencie definições importadas do arquivo de documentação.
- Exemplos fictícios válidos: `@ExampleDocumentation.create()` e `@Decorator.documentation(Docs.listExamples.summary, Docs.listExamples.description, Docs.listExamples.responses)`. Preserve o padrão existente, sem criar abstrações redundantes.
- Permita decorators simples como `@ApiConsumes('application/json')` e `@ApiBody({ type: ExampleQueryEntity })`, desde que não contenham schemas inline. DTOs e interfaces continuam nos arquivos de domínio conforme as convenções de nomenclatura.
- Preserve rotas, status HTTP, autenticação, filtros, pipes, validação e comportamento do endpoint. A documentação deve refletir fielmente requests, respostas e erros reais.
- Crie um spec correspondente ao arquivo de documentação, conforme a localização adotada pelo projeto. Valide metadados Swagger/OpenAPI observáveis (schemas, status, campos obrigatórios e erros aplicáveis), seguindo TDD, sem testes vazios.

## Encerramento

Revise o diff para confirmar limites de camada, cobertura de fluxos de sucesso/erro e alterações de configuração. Documente no resultado os comandos executados e os que não puderam ser executados.
