---
name: uniface-orm
description: Use the Uniface ORM in TypeScript applications to map entities, build API queries, load relations, and perform writes through transactions.
metadata:
  short-description: Use Uniface ORM
---

# Uniface ORM

Use this skill when implementing or changing code that uses the Uniface ORM. It adapts a TypeScript entity model to a Uniface JSON API; do not treat it as a SQL query generator.

## Establish the local contract

- Inspect the project's dependency and lock files, entity examples, bootstrap configuration, HTTP client setup, and tests before editing. Follow the installed version's public exports and types; do not assume another project's package name, routes, configuration keys, or API behavior.
- Find how the application configures services and constructs `UnifaceOrm`, including where its HTTP client comes from. Keep endpoints and credentials in the project's established configuration mechanism.
- Read [references/usage.md](references/usage.md) for the library's common mapping, query, and transaction patterns. Check installed source or declarations when behavior is version-sensitive or unclear.

## Implement with mapped properties

- Model API entities with `@ApiEntity`, fields with `@ApiField`, identifiers with `@ApiIdentifier` or the field identifier option, and relations with `@ApiJoin`. Use TypeScript property names in application queries and API field names only in mappings.
- Ensure identifier properties are mapped, relation join keys match the parent/child model, and entity modules are loaded before ORM use where registration depends on decorators.
- Use classes that can be instantiated without required constructor arguments when the hydrator creates instances and assigns fields.
- Build reads through `query()`. Specify only needed fields and relations, use pagination for potentially large results, and inspect `payload()` when diagnosing an unexpected API request.
- Use `relations()` for relation loading. Put relation-specific criteria in its relation options; nested objects in `where()` are not relation filters.
- Group related writes in `transaction()` when the API supports their dependency links. Keep delete-only operations separate from create/update operations. Use `addQuery()` only when the configured service supports transaction query responses.
- Preserve the application's error handling and test conventions. Verify generated payloads and hydrated results with focused tests or existing test utilities when changing mappings or query behavior.

## Boundaries

- Do not invent API fields, entity schemas, service routes, or transaction semantics. Confirm them from project-local contracts or ask for the missing contract.
- Do not place real credentials or production records in source, tests, examples, logs, or skill material. Use project configuration for secrets and fictional values in examples.
- Keep business rules in the application layer; the ORM is for mapping, request construction, transport, and response hydration.
