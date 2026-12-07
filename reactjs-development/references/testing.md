# Testes de frontend ReactJS

Siga as bibliotecas e scripts já configurados no `package.json`. Não presuma que o projeto usa Vitest, Jest, Testing Library ou uma API específica.

## Obrigatoriedade de testes por arquivo

Todo arquivo de código de produção deve possuir seu próprio `.spec.ts` ou `.spec.tsx`, independentemente da camada (`@core`, `@presentation` ou outra), sufixo ou existência de comportamento em runtime. Coloque o spec em um subdiretório `__test__` dentro do diretório do arquivo testado, mantendo no nome do spec o nome-base do arquivo de produção (por exemplo, `application/__test__/get-items.use.case.spec.ts`). Não use spec irmão. Cobertura indireta não substitui o spec próprio. Não crie specs para arquivos de teste nem mocks utilizados exclusivamente como insumos de teste.

| Artefato | Cobertura obrigatória |
| --- | --- |
| Caso de uso | Regras, resultados, interações e falhas pertinentes. |
| Gateway concreto | Contrato, requisição, resposta e propagação de falhas técnicas. |
| Registry e `key.ts` | Bindings, resolução, identidade e unicidade de tokens, conforme aplicável. |
| Entidade | Construção, invariantes, métodos, defaults e mapeamentos ORM pertinentes. |
| Interface, alias de tipo ou DTO declarativo | Contrato tipado e restrições de tipos, validados na compilação. |
| Interface de gateway | Igualdade das assinaturas esperadas, incluindo parâmetros e retornos. |
| DTO com comportamento em runtime | Contrato, validações, constraints, defaults e transformações pertinentes. |
| Enum | Membros, valores e compatibilidade contratual; validação tipada quando não existir em runtime. |
| Componentes e hooks | Renderização, interações, estado e efeitos observáveis. |
| Helpers, configuração, estilos e outros arquivos de produção | Contratos e comportamento observável pertinentes ao conteúdo. |

Avalie o conteúdo real, não apenas o sufixo. Um arquivo `*.entities.ts` com múltiplas declarações deve ter um spec que contemple todas as declarações relevantes. Para contratos puramente tipados, use asserções de tipo bidirecionais, contratos esperados independentes e casos inválidos quando pertinentes, garantindo que o comando de validação compile os specs e falhe em caso de divergência. Não substitua a validação por teste de existência de mock ou por casts inseguros. Não crie specs vazios, genéricos, tautológicos ou incapazes de detectar regressões.

## TDD e escopo de implementação

Para arquivos novos ou alterados, preserve RED, GREEN e REFACTOR; para declarações exclusivamente tipadas, confirme a falha e o sucesso na compilação. Ao tocar um módulo, inventarie todos os arquivos de produção e seus specs, incluindo domínio, aplicação, infraestrutura e apresentação. Crie ou complete os specs dos arquivos novos ou alterados e dos comportamentos afetados direta ou indiretamente. Se a demanda for cobertura integral, cubra todos os arquivos do escopo solicitado.

## Dívida preexistente e regras locais

- Compare o estado anterior e posterior: classifique lacunas introduzidas ou agravadas como findings do diff; lacunas que já existiam, em arquivos não alterados e sem comportamento afetado, como dívida preexistente.
- A classificação como dívida não dispensa a obrigação de possuir spec. Não amplie automaticamente a implementação para sanar dívida fora do escopo sem autorização.
- Execute ou verifique integralmente as regras obrigatórias locais, inclusive Danger e thresholds de cobertura. Se exigirem cobertura adicional, registre separadamente o bloqueio e solicite autorização para ampliar a implementação. Nunca desabilite regras, reduza thresholds ou crie testes artificiais para contornar a validação.

## Apresentação

Para apresentação, teste a interação observável: estados inicial, carregando, sucesso, vazio, erro, ações do usuário, validação e navegação quando afetados. Mocke a fronteira do registry ou gateway conforme o padrão local, sem testar detalhes internos de implementação.

## Convenções

- Use `describe` e `it` em inglês; preserve em português os textos de negócio apresentados ao usuário.
- Reutilize factories e mocks existentes. Mantenha mocks tipados com `satisfies` ou os tipos nativos da ferramenta, sem casts inseguros para esconder erros.
- Em casos de uso, verifique resultado, parâmetros e interações com gateways.
- Em gateway HTTP, valide request, adaptação técnica da integração, retorno conforme o contrato e propagação de falhas técnicas, sem realizar chamadas reais de rede.
- Teste parsing, normalização, validação, transformação orientada ao domínio e conversão de erros de negócio nos casos de uso responsáveis da camada `application`.
- Em componentes e hooks, aguarde atualizações assíncronas e asserte o resultado visível ou a interação pública, não estados privados.

Execute primeiro a suíte ou arquivo diretamente impactado. Antes de encerrar, execute `yarn lint` e `yarn test` ou os equivalentes definidos pelo repositório. Registre limitações causadas por dependências de ambiente, browser, serviço ou credenciais.
