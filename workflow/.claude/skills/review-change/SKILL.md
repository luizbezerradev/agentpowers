---
name: review-change
description: "Revisa diff, plano ou PR com foco em correção, critérios de aceite, regressão, simplicidade e evidência independente."
---
# Revisar

Identificar base e alvo corretos; incluir diff staged/unstaged e novos arquivos quando revisão local. Ler issue/critério e contexto associado se fornecido. Não alterar arquivos.

Quando independente for necessário (mudança crítica) ou útil/solicitado, delegar a `reviewer`: fornecer escopo, base/ref, critérios e caminhos relevantes. Não fornecer conclusões que enviesem. Se necessário, enviar diff focado obtido localmente; o agente pode ler contexto com suas ferramentas, mas não executar Bash. Para revisão externa, verificar o que foi realmente incluído.

Avaliar correção, integração, caminhos negativos, concorrência/erro, contratos, teste que protege comportamento e adequação a KISS/YAGNI/DRY e reuso Ponytail, sem reduzir robustez. Conferir fronteiras do projeto quando aplicável. Priorizar defeitos demonstráveis sobre estilo.

Relatar bloqueantes primeiro, cada achado com gravidade, arquivo/linha, cenário, consequência e proposta mínima; separar sugestões, apontar lacunas e arquivos lidos. Verificar achados no agente principal; resolver simples com autorização de implementação, escalar sensíveis. Revalidar após correção. Se revisão independente for exigida e não realizada, declarar pendente.

Para fluxos de usuário relevantes, consultar user-qa e delegar ao qa-specialist se houver necessidade de evidência independente. Falhas verificadas voltam para correção e revalidação.
