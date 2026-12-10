---
name: frontend-design
description: Planejar, criar, implementar e aprimorar interfaces web com identidade visual própria, UX, acessibilidade e responsividade. Use para telas, formulários, dashboards, landing pages, componentes, protótipos e redesign; complemente com a skill técnica do framework quando houver implementação.
license: Apache-2.0 (LICENSE.txt)
---

# Frontend Design

Adaptado e ampliado a partir da skill frontend-design da Anthropic (https://github.com/anthropics/skills/tree/main/skills/frontend-design, blob a5333457c414d20d625f307df945842c0952ecc3). Este arquivo foi reescrito em português e inclui orientações para sistemas corporativos, design systems, acessibilidade e validação.

## Objetivo

Crie interfaces reconhecíveis pelo contexto, não pela aparência de um template. A qualidade visual deve melhorar a execução das tarefas, nunca competir com ela. Entregue código funcional quando solicitado, não apenas uma representação visual.

## 1. Diagnóstico e direção

- Leia o briefing, instruções locais, telas semelhantes, componentes, temas, tokens, fontes e dependências existentes antes de propor alterações.
- Identifique público, tarefa principal, frequência de uso, volume de dados, restrições técnicas, identidade e dispositivos. Se faltarem detalhes não impeditivos, declare hipóteses; confirme somente decisões indispensáveis.
- Diferencie interfaces operacionais (eficiência, previsibilidade, densidade) de experiências editoriais ou promocionais (expressividade, narrativa). Não aplique hero, slogans ou elementos decorativos a telas transacionais sem necessidade.
- Em aplicações existentes, preserve identidade, navegação, comportamento, contratos e biblioteca de componentes. Em projetos novos, escolha uma direção visual específica ao assunto e justifique-a.

## 2. Planejamento antes do código

Faça duas passagens: concepção e crítica, depois implementação.

1. Defina objetivo visual e uma característica distintiva que tenha utilidade no contexto.
2. Planeje tokens: 4–6 cores base nomeadas quando criar um tema, cores semânticas de estado, tipografia (uma ou duas famílias), escala de tamanhos, espaçamentos, raios, bordas e elevação. Reutilize tokens existentes quando disponíveis.
3. Esboce a hierarquia e o layout com wireframe ASCII compacto, considerando desktop e mobile; explicite alinhamentos, ação principal e prioridades.
4. Questione se o resultado serviria igualmente para qualquer produto sem mudanças. Se sim, revise escolhas genéricas. Registre a decisão e o motivo de forma breve.
5. Para mudanças pequenas, reduza o planejamento ao necessário; não transforme ajustes locais em redesign completo.

## 3. Composição e identidade

- Use hierarquia clara, alinhamento consistente, contraste e espaços proporcionais; prefira estrutura útil a caixas decorativas.
- Evite repetir cards idênticos, sombras, gradientes, cantos exagerados, rótulos em caixa alta, números decorativos e animações de entrada como padrão universal. Use-os quando houver justificativa.
- Escolha tipografia conforme o produto e a legibilidade; não troque fontes estabelecidas apenas para parecer original. Em textos corridos, procure manter linhas abaixo de 80 caracteres.
- Use imagens, ilustrações e ícones pertinentes, com licença adequada; não invente ativos oficiais nem introduza dependências sem necessidade.
- Concentre a expressividade em poucos elementos. Use movimento principalmente para indicar mudança de estado, respeitando prefers-reduced-motion.

## 4. Interfaces operacionais

### Formulários

- Agrupe campos por finalidade e ordem natural de preenchimento; mostre rótulos, obrigatoriedade, ajuda e validação próximos ao campo.
- Em desktop, use grid responsivo para campos relacionados; dimensione campos conforme o conteúdo esperado (datas, códigos e valores não precisam ocupar toda a largura). Reserve largura maior para textos extensos.
- Em mobile, reorganize em uma coluna quando necessário, preservando ordem lógica de leitura e foco. Não reduza controles a tamanhos impraticáveis.
- Evite excesso de cards, espaçamentos verticais e rolagem. Preserve respiro, sem comprometer a legibilidade.
- Deixe ação primária clara; diferencie ações secundárias e destrutivas. Não acrescente campos ou etapas não previstos no negócio.
- Represente carregamento, envio, sucesso, erro, indisponibilidade, dados vazios, campos desabilitados e proteção contra envio duplicado quando aplicáveis.

### Dashboards e tabelas

- Priorize indicadores acionáveis, unidades, período de referência e contexto; não invente dados nem métricas.
- Escolha gráficos conforme a pergunta: comparação, tendência, distribuição ou composição. Evite ornamentação que prejudique a leitura.
- Use tabelas para detalhes comparáveis; alinhe valores numéricos, preserve cabeçalhos, filtros, ordenação e paginação conforme necessidade.
- Trate densidade, textos longos, grandes volumes e responsividade; permita rolagem localizada quando uma tabela não puder ser reorganizada sem perda de informação.

## 5. Acessibilidade e conteúdo

- Busque WCAG 2.2 AA: contraste de texto normal de 4,5:1, texto grande de 3:1 e componentes visuais essenciais de 3:1, conforme critérios aplicáveis.
- Garanta navegação por teclado, foco visível, semântica HTML, nomes acessíveis, associação de labels, mensagens de erro e alternativas textuais adequadas.
- Não dependa apenas de cor, hover ou gesto. Respeite zoom, redução de movimento e alvos de interação adequados.
- Use linguagem do usuário, verbos explícitos, mensagens acionáveis e terminologia consistente. Estados vazios devem orientar a próxima ação; erros devem indicar causa conhecida e recuperação possível.
- Não declare conformidade integral com WCAG sem evidências de avaliação.

## 6. Implementação e integração com outras skills

- Esta skill é a fonte central dos critérios de composição visual, densidade, responsividade, acessibilidade e experiência da pessoa usuária.
- Utilize-a como complemento da skill técnica responsável pela demanda. A skill técnica rege arquitetura, nomenclatura, separação de responsabilidades, TDD, testes e validações.
- Quando a demanda envolver implementação ou revisão de código, o fluxo principal deve ser conduzido pela skill técnica correspondente, que consultará esta skill quando houver impacto visual ou de interação.
- Quando esta skill for utilizada diretamente para planejamento visual ou prototipação, não carregue outras skills técnicas desnecessariamente.
- Não invoque novamente a skill técnica que originou a consulta, nem inicie carregamento recursivo de skills. Reutilize as instruções já carregadas no contexto da demanda.
- Decisões estruturais e aplicação de design patterns devem seguir as orientações da skill técnica responsável.
- Em caso de conflito, preserve as regras arquiteturais, os contratos, os testes obrigatórios e o design system do projeto. Informe conflitos que não possam ser resolvidos sem comprometer a usabilidade ou a acessibilidade.
- Se alguma skill estiver indisponível, informe e respeite as convenções locais; não instale dependências automaticamente.
- Reutilize componentes e tokens do design system (por exemplo Ant Design ou Material UI, se já adotados). Prefira configuração de tema e APIs públicas a sobrescritas frágeis de CSS.
- Evite estilos globais conflitantes, especificidade excessiva, duplicação, valores mágicos e alterações em regras de negócio fora do escopo.
- Preserve testes exigidos pelo projeto e pela skill técnica. Não substitua testes funcionais por screenshots.

## 7. Validação e autocrítica

Antes de concluir:
- Compare o resultado com o briefing e o wireframe; retire elementos que não ajudam a tarefa.
- Confira desktop, tablet e mobile, textos extensos, dados vazios, erros e estados interativos pertinentes. Use screenshots em navegador real quando disponível e revise a hierarquia, alinhamento, overflow e densidade.
- Verifique teclado, foco, contraste, zoom e redução de movimento; use ferramentas automatizadas disponíveis como complemento, não substituto de revisão manual.
- Execute os comandos de teste, lint e build exigidos pela skill técnica e pelo projeto quando aplicáveis.
- Informe decisões visuais, validações realizadas e limitações. Não declare que uma tela foi renderizada, testada ou validada quando isso não aconteceu.

Se a solicitação for apenas de design ou protótipo, não modifique código sem autorização; se for implementação, entregue a interface funcional dentro do escopo.
