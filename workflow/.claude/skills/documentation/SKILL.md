---
name: documentation
description: "Documenta comportamento confirmado, decisões arquiteturais e operação quando a mudança pede conhecimento durável; atualiza documentação existente sem criar burocracia."
---
# Documentar

Consultar `docs/README.md` e o template adequado. Preferir atualizar documento existente; não duplicar issue, diff ou conversa. Documentar comportamento verificável no código, restrições, decisão e motivo, operação/rollback quando pertinente. Não publicar segredo, dados de cliente ou host interno.

Ao mudar uma funcionalidade, atualize a documentação correspondente no local definido pelo projeto. Use o template FEATURE se ele for adequado. Decisão estrutural: ADR. Manter docs do site/produto e documentação de sprints/iniciativas existentes; atualizar tarefas e critérios somente quando comprovados. Para novas iniciativas, seguir convenções e templates Codeform. Adicionar a data de atualização conforme convenção. Sem documento novo se não houver valor durável.

Motion é opcional e exige autorização explícita; só nesse caso consultar `motion.md` e scripts em `motion/`. Não criar imagem/arquivo por decoração. Validar que documento aponta para caminhos reais; informar dependências externas não verificadas. Nenhum commit automático.
