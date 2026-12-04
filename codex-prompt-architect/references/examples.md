# Exemplos de prompts gerados

## A. Investigar divergência de estoque (somente leitura)

Cenário inteiramente fictício, com nomes, valores e rotas sintéticos.

```markdown
## Objetivo
Diagnosticar por que o resumo de estoque de um depósito fictício retorna 120 kg, enquanto a soma dos itens retorna 100 kg. Não alterar código.

## Evidências
- GET /example/warehouse/summary: depósito DEMO-01, data 2000-01-01 → total 120 kg.
- GET /example/warehouse/items: mesmo depósito e data → item A: 60 kg; item B: 40 kg; item C: null (indisponível).
- Não tratar null como zero nem assumir que a soma parcial representa o total.

## Fonte de verdade
Localize a especificação de estoque no projeto atual. Confirme a abrangência e a granularidade antes de comparar resultados.

## Tarefas
1. Localize as rotas, casos de uso e fontes de dados.
2. Compare filtros, joins, seleção temporal, unidades, arredondamento e disponibilidade.
3. Verifique as diferenças contra a especificação, citando arquivo:linha.
4. Identifique impactos e proponha testes de regressão.

## Entregável
Causa confirmada ou hipóteses pendentes, evidências, proposta por arquivo, impactos e testes.

## Critérios de aceite
Explicar a diferença de 20 kg ou demonstrar por que os resultados não são comparáveis.

## Restrições
Somente leitura. Sem alterações, instalação de pacotes, commits ou mudanças de banco.
```

## B. Implementação pequena e autorizada

```markdown
## Objetivo
Corrigir expiração de sessão: ao receber `401` por access token expirado, tentar renovar usando refresh token; se a renovação falhar, encerrar sessão com segurança.

## Escopo
Localize interceptores HTTP, serviço de autenticação e persistência de sessão existentes. Preserve arquitetura e contratos atuais.

## Tarefas
1. Identifique fluxo atual e comportamento de requests simultâneas.
2. Implemente renovação única para chamadas concorrentes e retry uma única vez da request original.
3. Na falha de refresh, limpe credenciais e redirecione ao login; evite loop infinito.
4. Adicione testes para sucesso, refresh inválido e concorrência.

## Entregável
Resumo do diff por arquivo e resultado dos testes executados. Informe testes não executados e motivo.

## Critérios de aceite
Sem erros `jwt expired` repetidos; nenhuma tentativa infinita; sessão encerrada quando não renovável.

## Restrições
Modifique apenas arquivos do fluxo de autenticação e testes associados. Não exponha tokens em logs.
```
