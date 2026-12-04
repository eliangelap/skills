# Persistência com ORM e prevenção de SQL Injection

Aplique estas regras ao implementar ou alterar persistência. A validação de entrada continua obrigatória mesmo com ORM.

## Acesso e segurança

1. Antes de implementar, procure e reutilize Repository e métodos existentes. Gateways acessam o banco por Repositories na infraestrutura; mantenha ORM fora de domínio e aplicação, preserve contratos e use o Repository associado à transação quando necessário.
2. Priorize métodos nativos do Repository: `find`, `findOne`, `findBy`, `findOneBy`, `exists`, `count`, `save`, `insert`, `update`, `delete` e `upsert`. Use operadores nativos como `In`, `Between`, `MoreThan`, `MoreThanOrEqual`, `LessThan`, `LessThanOrEqual`, `Like`, `IsNull` e `Not` quando adequados.
3. Use QueryBuilder quando os métodos nativos não atenderem adequadamente à consulta, inclusive por necessidades de desempenho; justifique tecnicamente a escolha. Agrupamentos, agregações, subconsultas e `HAVING` podem justificá-la. Parametrize todos os valores dinâmicos com bind parameters. `getRawMany()` e outros formatos de retorno do QueryBuilder são permitidos e não equivalem à execução de SQL arbitrário.
4. SQL direto é proibido sem autorização explícita e justificativa técnica, mesmo parametrizado. Isso inclui `repository.query()`, `dataSource.query()`, `manager.query()`, `queryRunner.query()`, `entityManager.query()`, `dataSource.sql()`, `manager.sql()` e mecanismos equivalentes do ORM ou driver. Não escreva SQL direto no Gateway. Não use `Raw()` para contornar as restrições.
5. Nunca concatene ou interpole valores externos em expressões SQL. Identificadores, tabelas, colunas, operadores e ordenações dinâmicos devem ser selecionados por allowlist, inclusive direção de ordenação. Valide arrays e trate explicitamente arrays vazios. Garanta que `null` e `undefined` não removam filtros involuntariamente.

Exemplos: prefira `repository.findOneBy({ email })` e `repository.findBy({ id: In(ids) })`; `createQueryBuilder('user').where('user.email = :email', { email })` é seguro quanto ao valor, mas não se justifica para essa consulta simples. Para arrays, use `IN (:...ids)` com `{ ids }` após validar e tratar a lista vazia. Para ordenar dinamicamente, mapeie a entrada para colunas conhecidas e restrinja a direção a `ASC` ou `DESC`.

## Legado e desempenho

Ao alterar Gateway ou Repository existente, identifique SQL direto no escopo e avalie sua substituição por métodos nativos ou QueryBuilder parametrizado. Preserve regras de negócio, filtros, ordenações, agrupamentos, cardinalidade, paginação e transações. Não faça refatorações fora do escopo sem autorização; informe ocorrências de SQL direto que não puderem ser corrigidas no escopo.

Evite N+1, relações desnecessárias, filtros em memória e consultas múltiplas evitáveis. Selecione campos necessários, use paginação e operações em lote quando aplicável, preserve índices e avalie o plano de execução de consultas complexas ou críticas quando possível. Não sacrifique desempenho apenas para evitar QueryBuilder; verifique regressões ao substituir SQL direto.

## Testes e entrega

Ao implementar ou modificar persistência, teste entradas válidas e inválidas, caracteres especiais e tentativas de SQL Injection; confirme que entradas maliciosas são tratadas como dados. Cubra parâmetros opcionais, nulos e indefinidos, arrays vazios e filtros e ordenações dinâmicas quando aplicáveis. Verifique que ausência de valor não elimina filtro involuntariamente. Use integração quando necessário para validar comportamento real do banco.

Antes da entrega, revise o código alterado e confirme a hierarquia, reutilização, justificativa do QueryBuilder, bind parameters, allowlists, ausência de SQL direto não autorizado e uso indevido de `Raw()`, transações, preservação de comportamento, testes de injeção, desempenho, N+1 e respeito ao escopo. Corrija violações obrigatórias: não considere a implementação concluída enquanto persistirem. Se uma limitação técnica impedir o cumprimento, informe arquivos e métodos afetados, justificativa, alternativas e riscos de segurança, manutenção e desempenho; solicite autorização antes de implementar uma exceção. Nunca ignore uma restrição silenciosamente.
