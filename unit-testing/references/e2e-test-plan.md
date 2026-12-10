# Plano de execução dos testes E2E

Use este roteiro quando houver dependências de banco, autenticação ou integrações entre cenários. Mantenha os nomes e caminhos reais apenas no plano privado do projeto.

## Preparação

1. Confirme que o banco, as filas e a autenticação apontam para um ambiente isolado de teste. Use credenciais de teste via configuração segura e nunca inclua seus valores no plano ou nos logs.
2. Localize os comandos de build, migração, seeds e testes no repositório-alvo. Faça o build apenas se necessário para o comando adotado.
3. Crie fixtures sintéticas e reutilizáveis para os pré-requisitos. Gere identificadores durante a preparação e passe-os aos testes dependentes, em vez de assumir registros já existentes.
4. Prefira que cada suíte prepare seus próprios dados. Se houver dependência inevitável entre suítes, declare a ordem no mecanismo adotado pelo projeto e execute sequencialmente. Com Jest, `--runInBand` evita concorrência, mas não define por si só a ordem das suítes.

## Ordem ilustrativa (PK/FK)

Os nomes, caminhos e relações abaixo são fictícios. Ajuste a tabela à estrutura e ao banco do projeto.

| Etapa | Suíte ou fixture de exemplo | Pré-requisito |
|---|---|---|
| 1 | Criar credencial temporária de teste com a permissão exigida | Provedor de autenticação de teste |
| 2 | `src/@server/modules/example-parent/__test__/example-parent.e2e-spec.ts` | Fixture de entidade pai |
| 3 | `src/@server/modules/example-child/__test__/example-child.e2e-spec.ts` | Identificador gerado para a entidade pai |
| 4 | Limpar os dados da execução | Excluir primeiro as entidades filhas, depois as pais |

Use a listagem do executor ou do script do projeto, quando disponível, para comparar as suítes selecionadas com a configuração. Confirme a ordem efetiva com o executor configurado para ordená-las; não dependa da ordem alfabética ou da ordem dos arquivos.

## Isolamento e reexecução

- Use permissões mínimas nas credenciais de teste. Teste a ausência de credencial ou de permissão em cenários próprios.
- Use serviços simulados ou instâncias dedicadas de teste para integrações externas. Não envie dados nem dispare tarefas em produção.
- Isole fixtures por execução, limpe dados em ordem compatível com as chaves estrangeiras e verifique que os testes podem ser reexecutados.
- Se documentar uma falha, registre a suíte, a dependência e o resultado esperado sem copiar registros de produção, tokens ou dados pessoais.
