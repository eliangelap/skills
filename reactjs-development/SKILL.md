---
name: reactjs-development
description: Desenvolver, corrigir, refatorar e testar frontends React 19 com Vite e Ant Design no padrão do projeto, especialmente módulos em `@core` e `@presentation`. Use para implementar telas, componentes, hooks, casos de uso, gateways, registries e testes; não use para apenas revisar diffs.
---

# Desenvolvimento ReactJS

Implemente a demanda aderindo à arquitetura e às convenções já presentes no repositório. Antes de editar, leia `package.json`, a configuração afetada e um módulo semelhante ao solicitado; esta skill é referência, não substitui o padrão concreto do projeto.

## Fluxo de trabalho

1. Delimite o impacto: domínio, aplicação, infraestrutura, apresentação, rotas, configuração ou integração.
   - Identifique se a demanda possui impacto visual ou na experiência da pessoa usuária.
   - Quando houver esse impacto, aplique obrigatoriamente a seção de integração com Frontend Design antes de planejar ou implementar a interface.
2. Em código pré-existente, antes de alterar lógica já existente, pergunte à usuária se essa lógica pode ser melhorada. Se ela autorizar, elabore antes da implementação um plano de alteração com objetivo, comportamento atual e proposto, camadas, casos de uso, contratos e testes afetados. Sem essa autorização, limite-se à mudança necessária e preserve a lógica existente fora do escopo.
3. Identifique uma referência equivalente no projeto. Para um módulo novo, use a estrutura mais próxima em `src/@core/modules` e `src/@presentation/modules`.
4. Preserve o fluxo `rota/página ou hook → mecanismo de injeção do projeto → caso de uso → contrato de gateway → adaptador HTTP`. Não instancie casos de uso em componentes e não faça IO diretamente em hooks ou componentes.
5. Trabalhe em TDD: escreva ou ajuste o spec, confirme a falha, implemente o mínimo necessário e valide em verde. Para contratos exclusivamente tipados, confirme RED/GREEN na compilação. Todo arquivo de código de produção, em qualquer camada, deve possuir seu próprio `.spec.ts` ou `.spec.tsx`, inclusive interfaces, aliases, DTOs declarativos, enums, registries e `key.ts`; mantenha cada spec em `__test__/` dentro do diretório do arquivo testado, sem specs irmãos. Não crie specs para testes ou mocks exclusivos de teste. Ao tocar um módulo, inventarie seus arquivos e identifique lacunas; crie ou complete os specs dos arquivos novos, alterados e dos comportamentos afetados. Registre lacunas não introduzidas nem agravadas como dívida preexistente, sem dispensar a obrigação de cobertura. Não amplie o escopo sem autorização; se uma regra local exigir cobertura adicional, registre o bloqueio e solicite autorização, sem contornar a validação. Siga integralmente [testing.md](references/testing.md).
6. Valide inicialmente no escopo alterado. Finalize com os comandos definidos pelo repositório — normalmente `yarn lint` e `yarn test` — e informe com clareza o que não pôde ser executado e por quê. Antes de qualquer commit, execute o comando de lint do projeto com correção automática (`yarn lint --fix` ou o equivalente definido pelo repositório) e revise as alterações produzidas antes do stage.

## Integração com Frontend Design

Consulte obrigatoriamente a skill `frontend-design` antes de planejar ou implementar demandas que possuam impacto visual ou na experiência da pessoa usuária, inclusive correções e refatorações que alterem a interface existente.

Considere impacto visual:

- Criação ou alteração de páginas, telas e componentes.
- Formulários, filtros, tabelas, dashboards e modais.
- Layouts, grids, espaçamentos e dimensões de controles.
- Temas, tokens, tipografia, cores, ícones e estilos.
- Responsividade, acessibilidade e navegação.
- Estados visuais de carregamento, erro, vazio, sucesso e indisponibilidade.
- Alterações de comportamento que afetem a interação ou a apresentação da interface.

Localize a skill instalada pelo nome `frontend-design` (no layout deste repositório, [SKILL.md](../frontend-design/SKILL.md)). Leia seu SKILL.md e as referências pertinentes à demanda.

Utilize a skill como fonte central dos critérios de composição visual, densidade, hierarquia, responsividade, acessibilidade e UX, sem reproduzir essas regras nesta skill.

1. Inspecione o design system, os tokens, os componentes e as telas existentes antes de propor alterações.
2. Aplique o planejamento visual proporcional ao escopo, conforme a skill `frontend-design`.
3. Preserve o Ant Design e as convenções de estilos adotadas pelo projeto.
4. Preserve integralmente a arquitetura, a separação de responsabilidades, a injeção de dependências, o TDD e os testes obrigatórios por arquivo.
5. Valide a interface conforme os critérios aplicáveis da skill `frontend-design`, sem substituir testes funcionais por validações exclusivamente visuais.
6. Informe as decisões visuais, as validações realizadas e as limitações encontradas.

Não utilize decisões de design para justificar alterações em regras de negócio, contratos, arquitetura, dependências ou comportamentos fora do escopo autorizado.

Para demandas exclusivamente técnicas, sem impacto visual ou de interação, dispense o carregamento da skill `frontend-design`.

Se a skill estiver indisponível, informe explicitamente a limitação, preserve as convenções locais e não declare seus critérios como integralmente validados. Não instale nem baixe dependências automaticamente.

## Integração com Design Patterns

Consulte obrigatoriamente a skill `design-patterns` em modo `--select` antes de decidir sobre criação ou reestruturação de módulos, refatorações estruturais, variações de regras, integrações, composição, redução de acoplamento ou novas abstrações. Use `--design` quando a demanda for validar uma especificação antes da implementação. Para ajustes triviais sem decisão de design, não carregue o catálogo desnecessariamente.

Localize a skill instalada pelo nome `design-patterns` (no layout deste repositório, [SKILL.md](../design-patterns/SKILL.md)). Leia seu SKILL.md e apenas as seções relevantes de suas referências. Se indisponível, informe a limitação e prossiga com as regras locais e conhecimento consolidado; não instale nem baixe dependências automaticamente.

1. Inspecione a arquitetura, os padrões e os contratos existentes no escopo da demanda.
2. Identifique o problema concreto e compare o padrão candidato com a solução atual e uma alternativa simples sem novo padrão.
3. Registre no planejamento a decisão, motivo, trade-offs, responsabilidades, contratos e testes afetados. Se não houver benefício demonstrável, mantenha a solução existente.
4. Implemente apenas o escopo autorizado, seguindo esta skill e TDD. A consulta de design não autoriza refatorações adicionais, alteração de contratos ou dependências.
5. Valide comportamento, variantes, regressões e falhas pertinentes ao padrão escolhido.

### Diretrizes específicas

- Avalie composição de componentes, hooks, funções e contratos tipados antes de abstrações orientadas a classes. Considere Strategy para variações de comportamento, State para transições complexas, Adapter para contratos externos e Facade para simplificar interfaces realmente complexas; são candidatos, não exigências.
- Preserve @core independente de React, regras de negócio em application e IO nos adaptadores, com acesso aos casos de uso pelo mecanismo de injeção existente. Não use hooks ou componentes para contornar essas fronteiras.
- Não introduza contexto global, HOC, render props, classes, gerenciador de estado ou memoização apenas para aplicar um padrão. Avalie ciclo de vida, regras de hooks, dependências reativas, cancelamento e concorrência de requisições quando pertinentes.

## Arquitetura e dependências

- Mantenha `@core` independente de React, React Router, Ant Design, `react-hook-form` e APIs do navegador. Ele contém regras de negócio, contratos, entidades e casos de uso.
- Use obrigatoriamente o sufixo `*.entities.ts` para DTOs (inclusive classes decoradas), enums e contratos de interfaces, exceto interfaces de gateway. Declare interfaces de gateway exclusivamente em `*.gateway.ts`, por exemplo, `order.gateway.ts`. Reserve `*.entity.ts` exclusivamente para entidades mapeadas no ORM, com uma entidade por arquivo. Não utilize `*.dto.ts`, `*.enum.ts`, `*.interface.ts` ou `*.contract.ts` para essas declarações. Os adaptadores concretos de gateway mantêm seus sufixos existentes, como `*.db.gateway.ts` e `*.http.gateway.ts`. Aplique a convenção a arquivos novos e alterados, atualizando imports e referências afetadas, sem renomeações em massa fora do escopo.
- Declare cada entidade de ORM em seu próprio arquivo `*.entity.ts`; não agrupe entidades no mesmo arquivo. Por exemplo, `PESSOA` e `ENDERECO` devem ficar, respectivamente, em `people.entity.ts` e `address.entity.ts`.
- Quando a demanda incluir migrations, crie cada uma em arquivo próprio. Só agrupe operações no mesmo arquivo quando elas alterarem a mesma tabela ou precisarem compor uma única transação inseparável; não combine alterações independentes de tabelas ou transações distintas.
- Em `@presentation`, concentre-se em UI, estado de interação, composição de rotas, contextos e hooks. Cálculos, parsing, normalização, validação de contrato e regras de negócio pertencem a `application`.
- Faça casos de uso dependerem de interfaces de gateway. `infra` apenas adapta HTTP ou outras integrações e implementa o contrato; regras de negócio nela são proibidas, inclusive decisões condicionais que definam resultado de negócio. Gateways não devem manipular dados de domínio (parsing, normalização, filtro, agregação ou transformação orientada à regra), aplicar regras de negócio, nem tratar, criar ou traduzir mensagens de erro; devem propagar a falha técnica conforme o contrato. Toda regra, parsing, validação ou normalização pertence a `application` e deve estar em um caso de uso, com contrato e testes próprios; quando for responsabilidade distinta, crie um caso de uso separado e componha-o explicitamente no fluxo principal.
- Quando uma integração precisar ser temporariamente substituída por dados mockados compatíveis com o contrato, declare o dado tipado em `domain/entities` e faça o gateway apenas retorná-lo em uma nova instância. Não declare dados mockados dentro de adaptadores de infraestrutura.
- Identifique e siga a injeção de dependências padrão do projeto. Com Inversify, registre e deixe o container instanciar casos de uso e gateways; use símbolos, bindings e acesso ao registry conforme o módulo de referência. Com injeção do Nest, marque os providers com `@Injectable()`, registre-os nos módulos e injete-os pelos construtores, usando tokens para interfaces quando necessário. Não instancie casos de uso ou gateways manualmente no código de produção fora do mecanismo de composição do projeto; testes podem instanciá-los com dublês.
- Nomeie toda declaração TypeScript nova ou alterada com o prefixo do seu tipo: aliases `type` começam com `T`, `interface` com `I` e `enum` com `E`, seguidos de PascalCase. Exemplos: `type TFilters`, `interface IFiltersProps` e `enum EFilterStatus`. Aplique a regra também a contratos, DTOs, props e tipos auxiliares. Mantenha arquivos de caso de uso em kebab-case, nomes de componentes exportados em PascalCase e hooks iniciados por `use`.
- Ao criar um caso de uso, derive o nome da classe exatamente do nome do arquivo: remova `.use.case.ts`, converta cada segmento kebab-case para PascalCase e acrescente `UseCase`. Exemplo: `get-status.use.case.ts` deve exportar `GetStatusUseCase`.
- Use aliases `@core` e `@presentation`, em vez de imports profundos. Agrupe símbolos do mesmo módulo em uma única declaração de import e use `import type` quando aplicável.
- Não use nem introduza `any` em código de produção, inclusive em props, estado, genéricos, retornos ou casts. O uso fica permitido exclusivamente em testes e mocks. No código de produção, defina um tipo ou interface que represente o contrato; quando isso não for possível com segurança, use `unknown` e estreite o valor antes de usá-lo. Não desabilite regras de TypeScript ou lint para contornar essa exigência.

Leia [architecture.md](references/architecture.md) ao criar ou reorganizar módulos, hooks, gateways, registries, rotas ou configuração. Leia [testing.md](references/testing.md) antes de delimitar a cobertura e ao escrever ou ampliar testes.

## React, Ant Design e estado

- Permita ternário simples com apenas uma condição. Não use ternários encadeados ou aninhados para múltiplas condições; extraia a decisão para uma estrutura independente, como `if`/`else`, `switch` ou função nomeada, preservando o comportamento.

- Verifique as regras locais de `rules/` e seus executores antes de implementar. Quando aplicarem o padrão de componentes, arquivos `.tsx`/`.jsx` iniciam com letra minúscula; diretórios com `index.ts` ou `index.tsx` também. Componentes com estilo local usam pasta própria com `index.tsx` e `styles.ts` (ou `style.ts` quando aceito). O nome do componente exportado permanece em PascalCase.
- Respeite os limites locais de tamanho: referência de 200 linhas por arquivo e 60 por função em `.ts`, `.js` e `.jsx`, ou 200 em `.tsx`, observando a configuração local. Divida responsabilidades quando necessário, sem alterar arquivos fora do escopo.
- Não transfira lógica de domínio ou chamadas de use case para `@presentation/*.utils.ts`; mantenha a regra em `application` e consuma o registry no componente ou hook. Quando a regra local restringir downloads e normalização em `.tsx`, use a abstração de aplicação e integração prevista no projeto, sem introduzir APIs de navegador no core.

- Prefira componentes com uma responsabilidade clara; extraia componentes ou hooks quando a composição, a regra de interação ou o estado se tornarem independentes.
- Não adicione comentários explicativos no meio do código. Prefira nomes, funções e estruturas autoexplicativas; mantenha apenas comentários exigidos por ferramentas, licenças ou convenções do projeto.
- Não use `style={{...}}` em `.tsx`; concentre estilos em `styles.ts` ou `*.styles.ts` e referencie-os pelo objeto de estilo.
- Use fonte reativa para valores de formulário que alteram a renderização, a validação ou o payload. Com Ant Design, prefira `Form.useWatch` a leituras imperativas de `form.getFieldValue()` ou `getFieldsValue()` durante o render.
- Declare dependências granulares em `useMemo`, `useCallback` e `useEffect`; não dependa do objeto inteiro quando apenas campos específicos são usados.
- Trate carregamento, vazio, erro e sucesso quando forem estados possíveis da tela. Siga a seção de delegação de lógica em `useEffect` e `useCallback`.
- Não inicie buscas dependentes de catálogos, permissões ou opções assíncronas antes que esses dados estejam prontos. Evite estados de tela temporariamente incorretos.
- Não deixe chamadas `Promise` sem `await`, `return`, `void` deliberado ou composição/tratamento equivalente. Nunca engula erros.
- Em `catch`, omita a variável quando ela não for usada: prefira `catch { ... }`. Declare `catch (error)` somente quando ela for necessária, por exemplo, para preservar a causa, registrar contexto ou converter a exception.
- Para retornos possivelmente nulos, avalie o contrato: use guarda explícita e estado/erro adequado quando a tela não puder prosseguir; use `?.` somente quando a ausência for realmente aceitável.
- Ao criar ou alterar uma mensagem de erro ou aviso, confirme que seu texto descreve corretamente a condição que a acionou e o contexto da operação. A mensagem deve ser clara e útil para a pessoa usuária, compatível com o estado mostrado na tela e sem revelar detalhes técnicos, stack traces, PII ou segredos. Diferencie falha, validação, indisponibilidade e aviso não bloqueante conforme o comportamento real do fluxo.

## Delegação de lógica em useEffect e useCallback

- Mantenha os callbacks de `useEffect` e `useCallback` restritos à orquestração: preferencialmente, uma única chamada a uma função nomeada, com passagem de argumentos e retorno quando necessário. Não implemente neles condicionais, loops, cálculos, transformação de dados, validações, tratamento de erros ou fluxos assíncronos com múltiplas etapas.
- Extraia a implementação para uma função nomeada fora do callback quando for lógica de apresentação simples; para um hook customizado quando envolver estado, ciclo de vida ou comportamento reativo reutilizável; e obrigatoriamente para um caso de uso em `@core/application` quando envolver regra de negócio, parsing, normalização ou validação de domínio/contrato, consumido pelo mecanismo de injeção do projeto. Não transfira regras de negócio para helpers ou hooks nem faça IO direto na apresentação.
- Chame hooks customizados apenas no nível superior de componentes ou outros hooks, nunca dentro de callbacks de `useEffect` ou `useCallback`. A regra de delegação também vale para os efeitos e callbacks internos dos hooks customizados.
- Preserve dependências reativas completas e granulares, identidade estável quando necessária, argumentos atuais, retorno e semântica assíncrona. Não suprima `exhaustive-deps`, não use referências apenas para esconder dependências e não crie ciclos de memoização. Preserve cleanup, cancelamento e proteção contra respostas obsoletas; admita o mínimo de código de integração indispensável ao ciclo de vida do React quando a extração comprometer a correção.
- Não declare o callback de `useEffect` como `async`; delegue a execução assíncrona com tratamento explícito de falhas. Retorne a função de cleanup quando aplicável. Não introduza `useEffect` ou `useCallback` desnecessários apenas para cumprir esta regra.
- Preserve TDD e os specs individuais obrigatórios dos arquivos novos ou alterados; teste as funções, hooks e casos de uso extraídos, além do comportamento observável, dependências, erros e cleanup quando pertinentes.

Exemplo incorreto:

```tsx
const handleChange = useCallback((value: string) => {
  if (value.trim() === '') {
    setMessage('Informe um valor');
  } else {
    setMessage('');
  }
}, []);
```

Exemplo correto (comportamento de apresentação, sem regra de negócio):

```tsx
const getMessage = (value: string) =>
  value.trim() === '' ? 'Informe um valor' : '';

const handleChange = useCallback(
  (value: string) => setMessage(getMessage(value)),
  [],
);
```

Se a identidade estável do callback for necessária, estabilize a função delegada de forma apropriada (por exemplo, extraindo a função pura para fora do componente e passando as dependências explicitamente), sem introduzir memoizações em cadeia. Para efeitos, prefira `useEffect(() => synchronize(), [synchronize])` quando a função de sincronização tiver identidade estável e retornar apenas cleanup ou nada.

## Segurança e configuração

- Obtenha autenticação pelo contexto ou interceptor existente, nunca lendo token manualmente de `localStorage`.
- Proteja rotas conforme o mecanismo já adotado e não exponha PII, secrets ou stack traces em notificações e logs.
- Use apenas variáveis de runtime `import.meta.env.VITE_*`; não use `process.env` no código executado pelo navegador e não deixe URLs, chaves ou credenciais hardcoded.
- Mantenha modais, notificações e cliente HTTP centralizados, reutilizando as abstrações da aplicação.
- Ao registrar falhas na observabilidade, use mensagem ou evento específico da operação e atributos que permitam diagnóstico, como operação, identificador técnico não sensível, código/categoria do erro e causa. Não registre mensagens genéricas como `erro ao processar`; a observabilidade não substitui tratamento explícito: após registrar, propague ou converta o erro conforme o contrato do fluxo e apresente o estado de erro adequado. Nunca capture uma exceção apenas para registrá-la e continuar silenciosamente.

## Encerramento

Revise o diff para confirmar direção das dependências, ausência de React em `@core`, contratos entre camadas, estados transitórios e cobertura dos fluxos de sucesso e erro. Relate os comandos executados e quaisquer limitações do ambiente.

Quando houver impacto visual, confirme a consulta à skill `frontend-design` e informe o resultado das validações visuais e de acessibilidade aplicáveis, distinguindo verificações executadas de verificações não realizadas.
