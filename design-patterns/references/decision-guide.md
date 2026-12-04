# Guia de decisão e integração

## Critério de escolha

| Problema comprovado | Candidato | Alternativa simples / condição de rejeição |
|---|---|---|
| Algoritmos intercambiáveis | Strategy | Função ou mapa tipado se não houver estado ou contrato complexo |
| Transições dependentes do estado | State | Enum e tabela de transições para poucos estados |
| Construção variável | Factory Method / Builder | Função de criação ou objeto de parâmetros |
| Famílias de produtos compatíveis | Abstract Factory | Factory simples para produto único |
| Contrato externo incompatível | Adapter | Ajustar diretamente contratos sob controle próprio |
| Responsabilidade transversal | Decorator / Proxy | Middleware ou interceptor nativo |
| Subsistemas complexos | Facade | Composição direta se o fluxo for simples |
| Persistência acoplada | Repository / Ports & Adapters | ORM existente, sem wrapper redundante |
| Falhas transitórias | Retry / Circuit Breaker | Timeout explícito; retry apenas quando seguro |
| Processos distribuídos | Saga / Pub/Sub | Transação local ou chamada direta se suficiente |
| Leituras e escritas divergentes | CQRS | CRUD convencional enquanto satisfizer a carga |

## Integração com as skills do repositório

- Node.js/NestJS: use nodejs-development e code-review-nodejs quando aplicáveis. Prefira DI nativa do projeto, contratos tipados, regras de negócio na camada definida pelo projeto e gateways como adaptadores técnicos. Priorize Repository do ORM; QueryBuilder quando necessário e justificado, parametrizado; SQL direto somente conforme autorização e regras da skill tecnológica. Não introduza um Repository genérico redundante. Strategy pode ser função ou provider; Decorator pode ser interceptor nativo; não crie Singleton manual se o container gerencia o ciclo de vida.
- React: use reactjs-development e code-review-reactjs. Prefira composição, hooks e funções; não imponha classes GoF. Preserve regras de hooks e separe efeitos de renderização.
- Java: use java-development; aproveite DI do framework e contratos existentes. Não crie factories ou proxies redundantes quando o framework resolve o problema.
- Revisão sistêmica: use ecosystem-architecture-review para fronteiras entre sistemas. Para testes, use unit-testing e a skill tecnológica; para planos destinados ao Codex, use codex-prompt-architect quando pertinente.

## Restrições e testes

- DI não implica container adicional; abstrações devem ter propósito verificável. Prefira composição à herança quando a variabilidade exigir substituição.
- Singleton exige análise de ciclo de vida, concorrência, escopo e isolamento dos testes.
- Retry exige limites, backoff, jitter, classificação de erros, timeout total e idempotência; não repita indiscriminadamente operações de escrita.
- Pub/Sub, Saga e eventos distribuídos exigem avaliar duplicatas, ordenação, idempotência, observabilidade, consistência eventual, compensação e falhas parciais; considere outbox quando publicação e persistência precisarem ser consistentes.
- CQRS não exige Event Sourcing; nenhum dos dois implica microserviços. Avalie custo operacional e necessidade real.
- Teste contratos, variantes, transições válidas e inválidas, falhas de integração e comportamento anterior. Para resiliência, use relógio controlado e simule falhas sem dependências reais nos testes unitários.

## Registro mínimo de decisão

Problema e evidência; restrições; opções (incluindo não aplicar padrão); decisão e motivo; trade-offs; contratos e responsabilidades; testes e critérios de aceite; riscos e reversão. Indique se é recomendação ou implementação autorizada.
