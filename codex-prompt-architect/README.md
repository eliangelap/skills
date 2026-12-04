# Codex Prompt Architect

Skill para o ChatGPT transformar descrições técnicas em prompts objetivos e econômicos para o Codex.

## Arquivos
- `SKILL.md`: instruções centrais, gatilhos e contrato de saída.
- `references/examples.md`: modelos de prompt de diagnóstico e implementação.

## Instalação
Envie o ZIP ou a pasta da skill para o recurso de Skills que sua versão do ChatGPT disponibilizar, preservando o arquivo `SKILL.md` na raiz. Se a interface não permitir importar Skills personalizadas, use o conteúdo de `SKILL.md` nas instruções de um GPT personalizado ou de um projeto.

## Exemplo de uso
"Use Codex Prompt Architect para transformar este bug em um prompt de investigação. Não quero alterar código ainda: [evidências]."

A skill produz instruções; não concede ao ChatGPT acesso ao repositório nem executa o Codex automaticamente.
