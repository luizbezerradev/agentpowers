---
name: pr-review
description: "Revisa PR do GitHub em modo somente leitura, cruzando issue, critérios, diff, CI e risco; retorna recomendação sem publicar."
disable-model-invocation: true
---
# Revisar pull request remoto

Identificar número/repo do PR; se ausente, pergunte. Usar operações de leitura, como gh pr view/diff/checks e gh issue view; incluir comentários relevantes, issue ligada, base/head e lista de arquivos. Não checkout, não publicar comentário, aprovar, alterar board ou merge. A recomendação é texto.

Buscar localmente quando a árvore corresponde ao head do PR; do contrário, usar git show para refs já disponíveis ou conteúdo por GET autenticado na referência exata (não use a versão local errada). Se leitura remota não estiver disponível, indicar lacuna. Delegar coleta ampla ao bulk-reader somente para arquivos locais acessíveis na referência correta. Conferir contexto e critérios; não presumir arquivo integral lido.

Aplicar review-change, audit-security se pertinente e convenções do repositório. Conferir status/resultado real dos checks, diferenciar pendente, falha e não verificado. Achados com caminho/linha, cenário e impacto; separar bloqueantes, melhorias e gaps. Recomendar aprovação, mudanças ou indeterminado se cobertura insuficiente. Nunca agir no GitHub.
