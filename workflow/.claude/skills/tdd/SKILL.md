---
name: tdd
description: "Implementa uma mudança autorizada por comportamento observável, com red-green-refactor quando a lógica é isolável e prova adequada nos demais casos."
---
# Implementar com evidência

Consulte o guia de evidência em `.claude/references/execucao-de-testes.md` e a política de testes do projeto.

- Verificar critérios, risco, estado Git e autorização de editar. Ler regras do módulo afetado e caminhos existentes; preservar trabalho alheio. Aplicar os princípios de ponytail; se houver alternativas de implementação, consultar .claude/skills/ponytail/SKILL.md.
- Para lógica isolável/bug, acrescentar teste de comportamento que falhe pela causa esperada; executar e verificar vermelho. Trabalhar em fatias verticais: um comportamento/teste por vez, implementação mínima, verde e refatoração mantendo verde; repetir até o aceite. Testar interfaces públicas e resultados observáveis, não chamadas privadas/estrutura interna; preferir fakes simples nas fronteiras e mocks somente quando necessários. Siga a cobertura definida pelo projeto e use asserções de comportamento. Preservar política mais específica do módulo. Nunca alterar teste preexistente para esconder falha; solicitar decisão antes de qualquer alteração em teste existente.
- Para UI visual, configuração ou docs não forçar teste artificial: escolher typecheck, lint, teste de integração, inspeção ou roteiro manual proporcional. Em segurança/dados/contratos, incluir casos negativos e integração segura.
- Testes focados, sequenciais e com ambiente isolado; use .claude/scripts/with-test-lock.sh para cada comando de teste (incluindo cobertura e mutação), com runner serial. Consultar `.claude/references/execucao-de-testes.md` e a configuração do runner antes de executar. Não rodar verificações pesadas sem aprovação. Não instalar dependência, alterar infraestrutura ou flexibilizar validações.
- Rodar verificações relevantes após a última alteração; registrar comandos, resultado e limitações. Se lint auto-fix tocar fora do escopo, revisar e comunicar; nunca apagar trabalho alheio. Se surgir risco sensível, parar apenas ação afetada.
- Entregar resumo do comportamento, arquivos, evidências e gaps; revisão conforme risco. Nenhum commit automático.

Mutação escopada na lógica crítica, conforme política do projeto e autorização para checks pesados; ao final da iniciativa, validação manual da UI quando pertinente. Não criar configuração de mutação sem decisão.
