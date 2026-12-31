---
name: plan-change
description: "Planeja mudanças incertas, maiores ou críticas com escopo, critérios, dependências, riscos, verificação e rollback; não exige documento para o trivial."
---
# Plano sob demanda

A partir de fatos da investigação e decisões do humano, definir objetivo, fora de escopo, critérios observáveis, solução mínima, impactos, testes/checks e riscos. Distinguir fatos de hipóteses; não inventar caminhos.

Para tarefa localizada, plano na conversa (3–5 itens) ou execução direta. Para mudança maior, agrupar por fatias entregáveis com dependências e validação. Para crítica, detalhar compatibilidade, autorização, migração/rollback e blast radius antes da intervenção; pedir confirmação apenas da ação sensível.

Se envolver iniciativa/sprint existente, mantenha seus artefatos e critérios de aceite atualizados. Se for útil persistir novo plano: usar `docs/templates/PROJECT_CONTEXT.md`, `SPRINT.md`, `ADR.md` conforme a convenção em `docs/README.md`. Não gerar sprint só para preencher formulário. Revisar o plano com outra perspectiva quando alto risco ou incerteza relevante; pedir ao `dry-run` que avalie viabilidade e lacunas sem implementar. Não disparar execução automaticamente.
