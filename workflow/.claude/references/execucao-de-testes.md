# Evidência por mudança

| Mudança | Verificação |
|---|---|
| Regra isolável ou correção de bug | Teste do comportamento. Confirme que falha pela razão esperada e passa depois da correção. Siga a cobertura exigida pelo projeto. |
| Integração entre componentes | Teste o contrato no ambiente de teste, usando os componentes reais no ponto que precisa ser verificado. |
| Jornada de usuário | Valide o fluxo no navegador ou no ambiente de teste, conforme o risco. Se faltar acesso ou ferramenta, indique o que ficou pendente. |
| Configuração ou documentação | Verifique se a configuração carrega ou se a documentação descreve o comportamento real. |
| Entrega de código | Use lint, checagem de tipos e regressão conforme o projeto. Registre o resultado depois da última alteração. |

Procure os comandos nas instruções do projeto, nos manifestos e no CI. Use ambientes isolados e dados sintéticos. Se vários worktrees compartilharem recursos de teste, use `.claude/scripts/with-test-lock.sh` com o runner serial, ou o mecanismo equivalente do projeto. Obtenha autorização para ações sensíveis e respeite a política de verificações pesadas.
