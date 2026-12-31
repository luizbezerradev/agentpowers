---
name: ponytail
description: "Antes de implementar ou revisar, verifica reuso, remoção de complexidade e a menor solução correta; aplicar quando houver mudança de código."
---
# Simplicidade antes de escrever

- Entenda o comportamento e a restrição real. Pode resolver com configuração, código existente ou removendo código desnecessário? Não alterar configuração sensível sem autorização.
- Busque por comportamento, símbolos, testes e utilitários com explore; leia as fronteiras do módulo. Reutilize a solução canônica; estenda no dono se necessário. Não copie um workaround.
- Prefira a menor mudança que atende todos os critérios, com nomes claros, fluxo linear e sem abstração antecipada. Abstraia por necessidade comprovada, não pela mera semelhança. Não introduza dependência por conveniência.
- Mantenha segurança, tratamento de falhas, integridade dos dados, testes, legibilidade e contratos. Menos linhas não é métrica de qualidade isolada. Não trocar correção por redução de tokens.
- Para alteração trivial aplique o princípio diretamente; para decisões de implementação com alternativas, use este guia. Registre em uma frase o que foi reutilizado e por que a abordagem é suficiente; não criar documento extra.
