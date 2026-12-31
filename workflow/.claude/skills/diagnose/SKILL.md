---
name: diagnose
description: "Diagnostica bugs, flakiness e regressões pela reprodução, hipóteses verificáveis e causa raiz."
---
# Diagnosticar

- Definir comportamento esperado, observado, condições e menor reprodução segura. Usar busca local e histórico/ocorrências; não presumir causa a partir de um log.
- Selecionar hipóteses plausíveis, testar a que separa melhor alternativas, coletar evidências. Evitar alterar várias variáveis ao mesmo tempo; não tocar produção.
- Distinguir causa, gatilho e consequência. Se reprodução falhar, relatar o que foi tentado e o que falta; não mascarar com retries.
- Com autorização de implementação, usar TDD para regressão: reproduzir falha, corrigir causa no menor escopo e confirmar comportamento. Não modificar testes existentes sem decisão explícita.
