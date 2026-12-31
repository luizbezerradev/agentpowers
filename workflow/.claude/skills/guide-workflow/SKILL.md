---
name: guide-workflow
description: "Ajuda a escolher a próxima capacidade do Agentpowers v3 quando uma demanda chega, respeitando liberdade do desenvolvedor e rigor por risco."
---
# Escolher como trabalhar

Identificar se o desenvolvedor quer estudar, implementar junto ou delegar. Se a intenção estiver clara, não pedir escolha extra; se estudo foi escolhido, aplicar grill-me + orientação quando ele pedir. Identificar objetivo, critérios, escopo e risco conforme `.claude/references/risk.md`. Não exigir artefatos nem gates fixos. Se o usuário já indicou uma capacidade, respeitar. Se pediu orientação, sugerir somente o próximo passo útil, com justificativa curta.

Capacidades combináveis: `explore` para investigação, `design` para alternativas/protótipo, `plan-change` para plano, `diagnose` para bug, `ponytail` para simplificar e reaproveitar, `tdd` para implementação com evidência, `user-qa` para validação de fluxos do usuário, `review-change` e `audit-security` para revisão, `deliver` para entrega, `documentation` para conhecimento durável, `parallel-work` para blocos realmente independentes.

Uma demanda leve pode terminar em uma conversa ou TDD direto; normal pode combinar exploração e revisão; crítica exige aprovação específica e prova proporcional, não cinco comandos. Sem transições automáticas. Se risco mudar, atualizar a decisão.

Modo de delegação escolhido: se útil, chamar frontend-specialist, backend-specialist ou qa-specialist conforme escopo; não forçar todos. Use dry-run para planos complexos/críticos quando revisão prévia agregar; ci-runner para comandos mecânicos autorizados. O principal conserva responsabilidade por integração e decisões. Sem agentes em cascata ou troca automática para Opus. Sonnet é recomendação padrão, não troca de modelo automática.
