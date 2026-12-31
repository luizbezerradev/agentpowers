---
name: deliver
description: "Converge para entrega ou PR com evidências, checagem dos critérios, convenções Git/CI e autorização expressa."
disable-model-invocation: true
---
# Entregar

Consulte o guia de evidência em `.claude/references/execucao-de-testes.md` e a política de testes do projeto.

1. Conferir raiz, status, arquivos novos, base e diff; validar critérios de aceite e riscos. Não exigir sprint se ela não existe. Se existir, atualizar só itens demonstrados.
2. Identificar comandos reais nos manifestos, no CI e na documentação. Executar verificações relevantes após última edição; testes sequenciais por unidade com .claude/scripts/with-test-lock.sh (runner serial). Delegar receita mecânica ao ci-runner Haiku quando volume justificar; conferir saída e exit code no agente principal. Para suíte completa, ci:check (quando existente) ou checks equivalentes autorizados; não confundir teste focal com CI integral. Não rodar testes pesados sem autorização, nem mudar setup para fazê-los passar. Registrar saída, exit code e falhas preexistentes separadamente.
3. Confirmar revisão proporcional, documentação do site/produto e das sprints aplicáveis preservada/atualizada, User-QA quando houver fluxo de usuário relevante; crítica exige validações e avaliação independente, segurança quando aplicável, e rollback quando necessário. Não declarar pronto com bloqueantes ou ausência de evidência obrigatória.
4. Propor resumo, riscos residuais e checklist de PR conforme template real. Use as regras de branch, commit, título de PR e merge do projeto. Para entrega formal, conferir issue vinculada e documentação de feature se aplicável; qualquer mutação de issue/board depende de autorização expressa.
5. Somente após autorização específica, criar commits, push da branch permitida e/ou PR (cada operação expressamente coberta). Respeite as branches protegidas e a política de deploy e merge. Se CI remoto ainda não rodou, acompanhar quando autorizado ou declarar pendência. Não afirmar aprovação que não viu.
