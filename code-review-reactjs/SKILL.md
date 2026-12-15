---
name: code-review-reactjs
description: Revisar diffs e branches de projetos frontend web do padrão do projeto em React 19 + Vite + Ant Design, comparando com a branch-base adequada e aplicando em profundidade as regras de arquitetura, danger rules, padrões de camadas e boas práticas de React/TypeScript. Usar quando a usuária pedir code review de MRs, branches, staged changes ou worktree.
---

# Regras de code review — WEB (React 19 + Vite + Ant Design)

Aplicar quando o MR for de um projeto **frontend web** do padrão do projeto


Fonte: README do projeto e `rules/*.rule.ts` do próprio projeto.

## Fluxo

1. Identificar o escopo do review.
   - Preferir `git diff origin/develop...HEAD` quando o repositório usar `develop`.
   - Caso contrário, usar `origin/main...HEAD` ou a base correta do projeto.
   - Para staged only, usar `git diff --cached`.
   - Para worktree, usar `git diff HEAD`.
2. Ler os arquivos alterados e o contexto suficiente para entender impacto e dependências.
   - Identificar mudanças com impacto visual ou na experiência da pessoa usuária.
   - Quando identificadas, aplicar obrigatoriamente a seção de integração com Frontend Design.
3. Revisar primeiro por bugs, regressões, riscos e ausência de testes.
4. Responder em **Português do Brasil**.
5. Restringir findings ao diff e aos comportamentos afetados; registrar separadamente dívidas preexistentes relevantes e bloqueios obrigatórios de validação. Identificar explicitamente o contexto não alterado.

## Integração com Frontend Design

Consulte obrigatoriamente a skill `frontend-design` quando o diff introduzir, alterar ou afetar interfaces visuais ou comportamentos de interação, mesmo quando a alteração não estiver diretamente em arquivos `.tsx` ou de estilos.

Considere, entre outros, alterações em:

- Páginas, componentes, formulários, filtros, tabelas, dashboards e modais.
- Layouts, grids, dimensões, espaçamentos e temas.
- Tokens e componentes do design system.
- Responsividade, acessibilidade e navegação.
- Estados visuais e comportamentos de interação.
- Hooks, configurações ou dados que afetem a renderização ou o comportamento da interface.

Localize a skill instalada pelo nome `frontend-design` (no layout deste repositório, [SKILL.md](../frontend-design/SKILL.md)). Leia seu SKILL.md e as referências pertinentes ao impacto identificado.

Utilize seus critérios como referência central da revisão visual, sem duplicá-los nesta skill.

1. Compare as alterações com o design system, os componentes e os padrões visuais existentes.
2. Avalie os critérios aplicáveis de composição, densidade, responsividade, acessibilidade e UX definidos pela skill `frontend-design`.
3. Registre findings quando houver violação de regra obrigatória aplicável ou problema concreto introduzido ou agravado pelo diff.
4. Informe arquivo, linha, evidência, impacto, severidade e alternativa de correção.
5. Classifique preferências estéticas sem impacto demonstrável como sugestões, não como bloqueios.
6. Preserve a prioridade de bugs, regressões, segurança, arquitetura e ausência de testes.
7. Quando disponível, utilize navegador real, screenshots e ferramentas de acessibilidade como evidência complementar.

Não declare que uma interface foi renderizada, testada visualmente ou validada quanto à acessibilidade quando houver apenas inspeção estática do código.

Não exija redesign, troca de biblioteca, alteração de identidade visual ou refatorações fora do escopo. Separe problemas preexistentes dos findings introduzidos pelo diff.

A consulta à skill `frontend-design` não substitui nenhuma validação técnica, teste obrigatório, Danger rule ou regra arquitetural desta skill.

Para diffs sem impacto visual ou de interação, dispense o carregamento da skill.

Se estiver indisponível, informe a limitação e identifique os critérios que não puderam ser verificados. Não instale nem baixe dependências automaticamente.

## Integração com Design Patterns

Em todo code review, avalie a necessidade de analisar design patterns dentro do diff. Consulte obrigatoriamente a skill `design-patterns` em modo `--code` quando houver mudança de arquitetura, responsabilidades, abstrações, composição, acoplamento, integrações ou padrões existentes, ou sinais concretos de anti-patterns. Em diffs triviais sem impacto de design, dispense o carregamento do catálogo.

Localize a skill instalada pelo nome `design-patterns` (no layout deste repositório, [SKILL.md](../design-patterns/SKILL.md)). Leia seu SKILL.md e apenas as seções relevantes de suas referências. Se indisponível, informe a limitação e prossiga com as regras locais e conhecimento consolidado; não instale nem baixe dependências automaticamente.

1. Restrinja a análise ao diff solicitado; leia código não alterado somente como contexto necessário. Não converta o review em auditoria geral nem gere relatório separado em docs/review, salvo solicitação explícita.
2. Identifique padrões pelo comportamento, avalie adequação e compare alternativas mais simples; não trate ausência de um padrão como defeito por si só.
3. Registre finding apenas quando houver violação de regra obrigatória ou problema concreto introduzido/agravado pelo diff. Cite arquivo e linha, evidência, impacto, severidade, alternativa e teste pertinente. Oportunidades opcionais devem ser identificadas como sugestões, não bloqueios; dívida preexistente deve ser separada dos findings do diff.
4. Preserve o formato, a prioridade de bugs/regressões/segurança e as demais validações desta skill. Não altere código nem refatore em um review apenas por consultar design-patterns.

### Diretrizes específicas

- Avalie composição, responsabilidades de componentes e hooks, contratos, DI, fronteiras entre @core e @presentation, adaptação de integrações, estado derivado, transições e efeitos. Prefira soluções idiomáticas React; não exija classes GoF, contexto global ou abstrações adicionais sem benefício demonstrável.
- Não use um padrão para justificar IO em componentes/hooks, dependência de React em @core, regras de negócio em apresentação ou infraestrutura, ou instanciação manual contrária ao registry do projeto.
- Verifique se a abstração preserva regras de hooks, reatividade, ciclo de vida, cancelamento, concorrência e tratamento de estados de erro quando aplicáveis; solicite testes que reproduzam o risco.

## Validações automáticas (`rules/`)

Aplicar as regras ao diff mesmo quando o pipeline ou o `Dangerfile` não estiverem ativos. Listas de arquivos ignorados são configuração local: não as reproduza nem as trate como convenção geral.

### Rules invocadas pelo `Dangerfile.ts`

| Arquivo | Regra que deve aplicar | Observações |
|---|---|---|
| `big-file.rule.ts` | Arquivo novo ou modificado **> 200 linhas**: comentar. Se cresceu por inflação sem refator, exigir split. | Avalie o tamanho e a coesão no contexto do diff. |
| `long-function.rule.ts` | Função > **60 linhas** em `.ts/.js/.jsx`; **> 200 linhas** em `.tsx`: comentar e sugerir extração. | Avalie a responsabilidade e a necessidade de extração. |
| `any-param.rule.ts` | `any` em parâmetros de funções: comentar. | Permitido exclusivamente em testes e mocks. Fora desses contextos, exigir tipo/interface que modele o contrato ou, quando isso não for possível com segurança, `unknown` com estreitamento antes do consumo. |
| `no-comment.rule.ts` | Qualquer comentário em `application/*.use.case.ts`, `domain/**/*.ts`, `infra/**/*.ts` e em qualquer `.ts/.tsx` de `@presentation/`: comentar. | Apenas `/* eslint-disable */` justificado |
| `inline-style.rule.ts` | `<elem ... style={{` em `.tsx`: comentar e exigir mover para `styles.ts`. | Mantenha estilos em arquivos próprios. |
| `component-folder-name.rule.ts` | Arquivos `.tsx`/`.jsx` em `src/` iniciam com minúscula, exceto nomes especiais aceitos; a pasta que contém `index.ts` ou `index.tsx` também inicia com minúscula. | Consulte as exclusões locais de testes e mocks. |
| `component-structure.rule.ts` | Arquivo `.tsx`/`.jsx` com estilo local usa pasta com `index.tsx` e `styles.ts` ou `style.ts`. | A regra detecta import local ou arquivo de estilo irmão. |
| `core-layer-spec.rule.ts` | Ao tocar um módulo, verificar todos os arquivos de produção de `application`, `domain` e `infra`, inclusive interfaces, aliases, DTOs, enums, registries e `key.ts`, quanto ao spec correspondente em `__test__/` dentro do diretório do arquivo testado. A rule verifica existência; avalie qualidade dos specs separadamente. Classificar findings do diff, dívida preexistente e bloqueios locais separadamente. | Arquivos de teste e mocks exclusivos de teste não exigem specs próprios. |

### Rules standalone

| Arquivo | Regra que deve aplicar | Notas |
|---|---|---|
| `core-architecture.rule.ts` | Módulo novo em `@core/modules/<mod>/` fora do padrão: comentar. | Pastas permitidas: `application`, `domain`, `infra`, `__mock__`, `__mocks__`; subpastas `__test__`; gateway só em `domain/` ou `infra/` fora de `__test__/` |
| `use-case-architecture.rule.ts` | Arquivo `<acao>.use.case.ts` em kebab-case, dentro de `application/`, sem `copy` no nome, com classe exportada cujo nome comece pelo PascalCase derivado do arquivo e termine em `UseCase`: `get-status.use.case.ts` → `GetStatusUseCase`. | Qualquer desvio: comentar |
| `use-case-import.rule.ts` | `import ... from '*.use.case'` fora de `src/@core/modules/<mod>/infra/*.registry.(ts|js)`: comentar. | Hook/componente deve consumir via registry |
| `domain-files.rule.ts` | Inspeciona arquivos `domain-entities.ts`, `domain-entity.ts` e `domain-gateway.ts`: respectivamente declarações exportadas de tipo/interface/enum; classe/tipo/interface; e uma interface exportada `I*Gateway`. A convenção geral de sufixos desta skill é verificada separadamente. | Qualquer const/função: comentar |
| `react-usage.rule.ts` | Verifica aritmética em inicializadores e corpo de `useEffect` em `.tsx`; nos arquivos alterados, detecta padrões de download e normalização em `.tsx` e imports de domínio/registry em `@presentation/*.utils.ts`. A regra adicional desta skill também se aplica a `useCallback`, conforme a seção de delegação de lógica. | Exigir mover para use case/helper |
| `run-react-usage.js` | Runner standalone para `react-usage.rule.ts`. | Aplicar no diff também |

O runner passa arquivos alterados às rules, mas algumas percorrem o repositório ou complementam os candidatos com arquivos existentes; confirme o escopo efetivo em cada implementação. Reporte violações fora do diff como dívida preexistente ou bloqueio do runner, sem classificá-las como finding introduzido pela alteração revisada.

## Cobertura obrigatória por arquivo

Consulte [a referência de testes de desenvolvimento ReactJS](../reactjs-development/references/testing.md) como fonte central dos critérios. Todo arquivo de código de produção deve possuir seu próprio spec em `__test__/` dentro do diretório correspondente, inclusive em `@presentation` e demais camadas; spec irmão não atende à convenção e cobertura indireta não substitui spec próprio. Interfaces, aliases e DTOs declarativos exigem testes de contrato tipados efetivamente compilados; enums exigem validação de membros, valores e compatibilidade. Preserve specs de registries e `key.ts`. Não aceite testes vazios ou tautológicos; não exija specs de testes ou mocks exclusivos de teste.

Inventarie todos os arquivos de produção do módulo tocado. Compare com a base e avalie os consumidores e comportamentos afetados, mesmo quando não alterados diretamente. Classifique:

- **Finding do diff:** spec obrigatório ausente ou insuficiente em arquivo novo ou alterado, comportamento afetado sem cobertura pertinente, ou cobertura removida/agravada pelo diff.
- **Dívida preexistente:** lacuna já existente em arquivo não alterado e sem comportamento afetado. Continua sendo violação da política geral, não dispensa de cobertura; não a apresente como regressão nem exija correção fora do escopo sem autorização.
- **Bloqueio obrigatório:** falha de Danger, pipeline ou regra local obrigatória, inclusive quando causada por dívida preexistente. Registre o efeito sobre a aprovação separadamente, sem ocultar a origem da falha.

Leia a implementação local de `core-layer-spec.rule.ts`, o Dangerfile e as configurações de cobertura. Preserve a execução ou verificação integral das regras obrigatórias, mesmo quando percorrerem todo o módulo. Não ignore regras, reduza thresholds nem crie specs artificiais para contorná-las. Preserve o TDD e não presuma RED/GREEN apenas pela existência de specs; informe evidências, comandos, resultados e limitações. Não transforme a revisão em auditoria geral do repositório.

## Camadas e responsabilidades

| Camada | Path | Responsabilidade |
|---|---|---|
| `@core` | `src/@core/modules/<dom>/` | Lógica de negócio: entities, use cases, gateways. Sem React. |
| `@presentation` | `src/@presentation/modules/<dom>/` | UI: pages, components, hooks, contexts, rotas |
| `@presentation/components` | `src/@presentation/components/` | Componentes reutilizáveis |
| `@presentation/config` | `src/@presentation/config/` | Configuração de UI |

**Regra de ouro:** zero React em `@core` e zero lógica de cálculo/negócio em `.tsx`.

Quando o diff incluir migrations, verificar que cada migration está em arquivo próprio. Só aceitar operações agrupadas no mesmo arquivo se alterarem a mesma tabela ou precisarem compor uma única transação inseparável; apontar alterações independentes de tabelas ou transações distintas agrupadas na mesma migration.

## Estrutura esperada de `@core/modules/<dom>/`

```text
application/<acao>.use.case.ts
domain/<name>.entity.ts
domain/<name>.entities.ts
domain/<name>.gateway.ts
infra/<name>.http.gateway.ts
infra/<name>.container.registry.ts
__mock__/
```

`domain/entity` e `domain/gateway` podem orientar a organização conceitual de um módulo. Antes de sugerir ou aceitar essas subpastas fisicamente, confirme que a regra de arquitetura do repositório as permite; se as instruções locais exigirem camadas planas, respeite essa convenção e as exceções documentadas.

## Violações arquiteturais que deve apontar

- Duas ou mais entidades de ORM declaradas no mesmo arquivo. Exigir um arquivo `*.entity.ts` por entidade; por exemplo, `PESSOA` e `ENDERECO` devem ficar em `people.entity.ts` e `address.entity.ts`, respectivamente.
- `@presentation/**` importando use case diretamente em vez de registry.
- `@core/**` importando `react`, `react-router`, `antd` ou `react-hook-form`.
- `application/<x>.use.case.ts` fazendo `axios` direto em vez de gateway.
- `domain/**` importando de `application/` ou `infra/`.
- `infra/<x>.http.gateway.ts` sem implementar `I<Name>Gateway`.
- Qualquer regra de negócio em `infra/**`, inclusive decisões condicionais que definam resultado de negócio. A infraestrutura só adapta integrações, persiste ou transporta dados. Exigir que a regra seja movida para `application/` e implementada em um caso de uso, com contrato e testes próprios; quando for responsabilidade distinta, exigir um caso de uso separado, composto explicitamente pelo fluxo principal. Parsers, normalizações e validações também pertencem a `application/`.
- Em gateways, manipulação de dados de domínio (parsing, normalização, filtro, agregação ou transformação orientada à regra), regras de negócio e tratamento, criação ou tradução de mensagens de erro. Exigir que esses comportamentos sejam movidos para `application/`; o gateway deve apenas adaptar a integração e propagar a falha técnica conforme o contrato.
- Imports profundos `../../../` em vez de `@core` ou `@presentation`.

## Container Registry (Inversify)

```ts
// correto
import { crop } from '@core/modules/crop/infra/crop.container.registry';
const result = await crop.create.execute({ ...params });

// errado
new CreateCropUseCase(...)
import { CreateCropUseCase } from '@core/modules/crop/application/create.use.case';
```

## Naming

- Verificar obrigatoriamente os sufixos dos arquivos novos ou alterados: DTOs (inclusive classes decoradas), enums e contratos de interfaces, exceto interfaces de gateway, devem estar em `*.entities.ts`; interfaces de gateway devem estar exclusivamente em `*.gateway.ts`; entidades mapeadas no ORM devem estar exclusivamente em `*.entity.ts`, uma por arquivo. Comentar desvios, incluindo interfaces de gateway em `*.entities.ts`. Adaptadores concretos de gateway mantêm seus sufixos existentes, como `*.db.gateway.ts` e `*.http.gateway.ts`. Não exigir renomeações em massa de arquivos fora do escopo do diff; reportar convenções legadas como dívida preexistente.

- Exigir que todo alias `type` novo ou alterado comece com `T`, toda `interface` nova ou alterada comece com `I` e todo `enum` novo ou alterado comece com `E`, sempre seguidos de PascalCase. Exemplos válidos: `type TFilters`, `interface IFiltersProps` e `enum EFilterStatus`. Comentar cada declaração do diff que não cumprir a convenção, inclusive contratos, DTOs, props e tipos auxiliares.
- Use cases em arquivo kebab-case e classe derivada exatamente do arquivo: remova `.use.case.ts`, converta os segmentos para PascalCase e acrescente `UseCase` (`get-status.use.case.ts` → `GetStatusUseCase`).
- Componentes exportados em PascalCase; arquivos `.tsx`/`.jsx` e pastas com `index.ts`/`index.tsx` iniciam com minúscula quando a regra local se aplica. Componentes com estilos locais usam pasta com `index.tsx` e `styles.ts` ou `style.ts`.
- Hooks iniciados por `use`, conforme a extensão e convenção do projeto.

## Auth, observabilidade, HTTP, env e rotas

- Token de auth deve vir do contexto/interceptor, não de `localStorage` manual.
- Rotas protegidas devem estar corretamente guardadas em `routes.tsx`.
- Verificar se toda mensagem de erro ou aviso nova ou alterada é coerente com a condição que a dispara e com o contexto da operação. Apontar mensagens genéricas, contraditórias, atribuídas à causa errada ou que indiquem sucesso/continuidade quando o fluxo falhou; exigir texto claro, acionável quando aplicável e compatível com o estado exibido pela UI. Não expor detalhes técnicos, stack traces, PII ou segredos à pessoa usuária.
- `console.log` em produção deve ser apontado.
- Nunca logar PII como CPF ou e-mail completo.
- Apontar registros de observabilidade com mensagem ou evento genérico, como `erro ao processar`, que não identifiquem a operação nem tragam contexto técnico seguro para diagnóstico. Exigir operação, identificador técnico não sensível quando aplicável, código/categoria e causa do erro.
- Apontar `catch` que apenas registra na observabilidade e permite a continuação silenciosa do fluxo. O erro deve ser propagado ou convertido conforme o contrato após o registro, e a UI deve receber o estado de erro adequado; observabilidade não é tratamento de erro.
- Apontar `catch (error)` quando `error` não for usado no bloco. Nessa situação, exigir `catch { ... }`; declarar a variável somente quando ela for necessária, por exemplo, para preservar a causa, registrar contexto ou converter a exception.
- `*.http.gateway.ts` deve usar o client centralizado via DI.
- Gateways HTTP devem propagar falhas técnicas conforme o contrato da integração, sem criar, converter ou traduzir exceptions e mensagens de domínio.
- Quando necessária, a conversão de falhas técnicas em exceptions de domínio deve ocorrer no caso de uso responsável da camada `application`.
- Ao encontrar acesso a propriedade, método ou índice após chamada cujo retorno possa ser `null` ou `undefined`, comentar a ausência de guarda com optional chaining (`?.`), pois ela pode causar `TypeError: Cannot read properties of null`.
- Não exigir `?.` cegamente: avaliar o contrato do fluxo. Quando a tela, o componente ou a ação não puder continuar corretamente sem o objeto, exigir uma validação/guarda explícita que interrompa o processamento, exiba o estado de erro apropriado ou use a exception padronizada; optional chaining que apenas propaga `undefined` nesse caso é bug.
- Toda env de runtime deve usar `VITE_`.
- `process.env.X` em runtime deve ser apontado; usar `import.meta.env.VITE_X`.
- URL ou credencial hardcoded deve ser apontada.

## Anti-patterns que deve vetar

- Trate ternários encadeados ou aninhados com múltiplas condições introduzidos ou agravados pelo diff como erro bloqueante e exija sua extração para uma estrutura independente, como `if`/`else`, `switch` ou função nomeada, preservando o comportamento. Ternário simples com apenas uma condição é permitido. Registre ocorrências preexistentes fora do diff separadamente, sem atribuí-las à alteração revisada.

- Hook customizado fazendo IO direto com `fetch` ou `axios`.
- Componente com mais de uma responsabilidade.
- Use case lendo `import.meta.env` direto.
- Método `async` ou função que retorna `Promise` chamado sem `await`, `return`,
  `void` explícito, composição (`Promise.all`, `Promise.allSettled`, etc.) ou
  tratamento equivalente no fluxo. Tratar isso como finding porque a execução
  pode seguir com estado inconsistente, erro não observado ou corrida.
- Use case com `try/catch` engolindo erro.
- Modal ou notification global instanciado em vários lugares.
- Imports circulares.

## Delegação de lógica em useEffect e useCallback

- Verificar obrigatoriamente callbacks novos ou alterados de `useEffect` e `useCallback`, inclusive em hooks customizados. Devem apenas orquestrar chamadas a funções nomeadas, preferencialmente uma única chamada, com passagem de argumentos e retorno quando necessário.
- Registrar finding quando o diff introduzir ou agravar lógica inline: condicionais, loops, cálculos, transformações, validações, tratamento de erros ou fluxos assíncronos com múltiplas etapas. Exigir extração para função nomeada (apresentação simples), hook customizado (estado e ciclo de vida) ou caso de uso em `@core/application` (regras de negócio, parsing, normalização e validação de domínio/contrato), acessado via injeção existente. Não aceitar apenas mover regra de negócio para outro helper ou hook.
- Exigir que hooks customizados sejam chamados no nível superior de componentes ou outros hooks, nunca dentro de callbacks de efeitos ou memoização. Verificar também os callbacks internos dos hooks extraídos.
- Validar dependências completas e granulares, identidade de funções, closures, retorno, tratamento assíncrono, cleanup, cancelamento e concorrência. Não aceitar supressão de `exhaustive-deps` ou referências usadas para ocultar dependências. Não exigir extração artificial do mínimo indispensável à integração com o ciclo de vida quando isso comprometer a correção; não exigir memoização desnecessária.
- Exigir specs individuais dos arquivos novos ou alterados conforme a política de testes, incluindo regressões de comportamento e ciclo de vida quando aplicáveis. Reportar dívida preexistente separadamente e restringir findings ao diff e comportamentos afetados.
- Consultar a seção correspondente de [reactjs-development](../reactjs-development/SKILL.md) para exemplos e critérios de implementação.

## Estados transitórios e reatividade em React/Antd

Apontar no diff problemas que gerem UI inconsistente, recarga desnecessária ou
estado derivado stale, especialmente em filtros, tabelas e formulários.

- `useCallback` ou `useMemo` dependente de objeto inteiro (`filter`, `params`,
  `options`, etc.) quando o código usa apenas alguns campos específicos:
  comentar e sugerir dependências granulares. Isso evita reruns por identidade
  nova sem mudança semântica.
- Não marcar como problema um suposto “duplo disparo” apenas por haver valor
  derivado e objeto-base juntos nas deps. O problema real a apontar é
  dependência ampla demais, não duplicidade automática de `useEffect`.
- `useMemo` ou `useCallback` lendo `form.getFieldsValue()`, `form.getFieldValue()`
  ou APIs imperativas equivalentes do Ant Design como base para estado derivado:
  comentar quando isso for usado sem uma fonte reativa como `Form.useWatch`,
  porque `form` é estável e o cálculo pode ficar stale.
- Campos obrigatórios, habilitação de botão, mensagens de validação ou visões
  condicionais não devem depender de leitura imperativa do formulário durante
  render sem watch explícito.
- Fluxos com `syncFiltersWithUrl`, auto-search, carga inicial por query string
  ou hidratação assíncrona não devem disparar busca antes de dados auxiliares
  necessários estarem carregados (`availableItemIds`, options de select,
  catálogos, permissões, etc.). Se o payload inicial puder sair incompleto e
  classificar a tela de forma errada, comentar.
- Quando um booleano de modo de tela (`isFullSave`, `isPartialView`,
  `canEdit`, etc.) depende de dados assíncronos e controla colunas, alertas ou
  ações, verificar se existe risco de iniciar em estado incorreto por falta de
  dados auxiliares. Apontar tanto “flash” visual quanto estado incorreto
  persistente.

## Boas práticas gerais para código novo do diff

Apontar toda violação encontrada em linhas novas ou alteradas.

1. Sem recursão; sem `break`/`continue` aninhados; máximo **3 níveis** de `if/for/while`; preferir early return.
2. Loops com limite verificável; preferir `for...of`; `while` exige contador-guarda; nunca `while(true)` sem justificativa.
3. Não criar arrays, objetos ou `Map` dentro de loop quando o objetivo é acumular fora dele.
4. Função com responsabilidade única; nome não deve usar `e` ou `ou` para juntar ações distintas.
5. Função pública nova deve ter validação de pré-condição e checagem de estado/resultados quando fizer sentido.
6. Preferir `const` a `let`; nunca `var`; não reutilizar variável para papéis diferentes.
7. Validar params no começo de funções exportadas; nunca ignorar retorno relevante de Promise.
8. Sem `any` em código de produção; permitir exclusivamente em testes e mocks. Sem `import * as` sem motivo; usar `import type` para tipos puros. Fora de testes e mocks, apontar `as any`, `: any`, `any[]`, `Promise<any>` e demais usos; exigir tipo/interface adequado ou, quando o contrato não puder ser definido com segurança, `unknown` com estreitamento antes do consumo. Não aceitar desabilitação de TypeScript ou lint como contorno.
9. `async` com tratamento explícito; nunca `catch` vazio ou só com `console.log`; preferir erro custom com `status` ou `code` quando houver padrão do projeto. Se uma chamada assíncrona nova do diff não estiver aguardada, retornada ou descartada de forma deliberada com `void`, apontar.
10. Vigiar complexidade cognitiva, número excessivo de parâmetros, string literal repetida, código morto e não usado.
11. Não expor stack ao cliente; sanitizar input; secret via env; rota protegida deve validar auth/autz; sem `debug=true` ou logs verbosos em produção.

## Formato da resposta

1. Listar findings primeiro, do mais grave para o menos grave, com referência de arquivo e linha quando possível.
2. Listar separadamente bloqueios obrigatórios de validação e dívidas preexistentes relevantes, quando existirem.
3. Informar testes e validações executados, resultados e limitações.
4. Depois listar perguntas abertas ou assumptions.
5. Encerrar com um resumo breve apenas se agregar valor.
6. Se não houver findings do diff, dizer isso explicitamente, mesmo quando houver dívidas preexistentes ou bloqueios, e esclarecer se estes impedem a aprovação.

Antes de qualquer commit, executar o comando de lint do projeto com correção automática (`yarn lint --fix` ou o equivalente definido pelo repositório) e revisar as alterações produzidas antes do stage.
