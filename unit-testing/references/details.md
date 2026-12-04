# Guia genérico de arquitetura para testes

Este guia descreve padrões possíveis, não a configuração de um sistema real. Confirme cada convenção no repositório atual antes de utilizá-la.

## Estrutura e composição
- Identifique o bootstrap HTTP, módulos, validação, documentação e configuração no código atual.
- Em projetos modulares, localize domínio, aplicação, infraestrutura, composição de dependências, controllers e workers. Preserve as fronteiras e a direção das dependências.
- Casos de uso dependem de contratos; gateways implementam persistência e integrações. Confirme como registries ou containers resolvem dependências e teste os bindings relevantes.
- Use um módulo equivalente como referência de organização, sem impor caminhos ou símbolos inexistentes.

## Integrações e infraestrutura
- Localize a configuração de banco, cache, storage, filas e observabilidade somente quando necessária ao teste.
- Use mocks tipados para dependências externas em testes unitários; verifique contratos, erros, limites, efeitos colaterais e precisão.
- Para testes de integração e E2E, utilize ambientes isolados, fixtures fictícias e configurações autorizadas, nunca credenciais ou dados de produção.

## Segurança
- Valide autenticação e autorização com a identidade efetivamente autenticada. Não aceite identificadores fixos ou placeholders em produção.
- Teste acesso permitido, negado e isolamento de escopo. Não exponha tokens, dados pessoais, detalhes internos ou payloads sensíveis em logs e fixtures.

## Fluxos HTTP e assíncronos
- Controllers validam entradas e delegam aos casos de uso conforme as convenções locais; teste status, contratos e tratamento de erros.
- Workers e produtores devem ser testados quanto a payload, falhas, retries, idempotência e efeitos colaterais quando aplicável.
- Verifique a composição e o ciclo de vida de schedulers quando existentes, usando dublês adequados.

## Configuração e validação
- Consulte package.json e instruções locais para versões, scripts de lint, testes, build e configuração.
- Não presuma tecnologias, caminhos, nomes de variáveis ou infraestrutura. Registre limitações reais e valide somente com recursos autorizados.
