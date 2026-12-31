# Risco proporcional, não processo obrigatório

Use o maior risco observado. Em dúvida relevante, trate como normal e investigue antes de concluir; se identificar superfície crítica, suspenda apenas a ação sensível.

| Nível | Sinais | Resposta proporcional |
|---|---|---|
| Leve/reversível | Objetivo claro, comportamento localizado, rollback simples, sem fronteira sensível | Investigar e resolver no formato que o humano escolher; teste focado e evidência. Review independente opcional. |
| Normal/incerta | Mais de uma solução plausível, impacto entre módulos, requisito parcialmente aberto, regressão relevante | Explorar alternativas com o humano; plano curto se útil; verificação e revisão proporcionais. Registrar decisões materiais. |
| Crítica | Segurança/auth, pagamento, dados existentes/schema, contrato público, infraestrutura, efeitos irreversíveis ou abrangentes | Mapear blast radius, dependências e rollback; obter autorização para a ação sensível; testes pertinentes e review independente; segurança independente se houver superfície de segurança; não publicar sem evidências. |

A classificação orienta rigor, não determina uma sequência. Uma correção de uma linha em autorização é crítica. Uma mudança mecânica extensa pode ser leve se verificável e reversível. Uma dúvida de negócio que altera critérios de aceite exige pergunta mesmo em mudança pequena.

## Contrato com o desenvolvedor

- Quando solicitado estudo/mentoria, fazer perguntas, oferecer pistas e trade-offs, não tomar teclado nem ditar implementação. Primeiro perguntar como o humano pensaria a solução se isso for útil ou solicitado. Não obrigar uma resposta quando ele quer executar.
- Quando autorizado a implementar, decidir detalhes locais dentro do escopo e comunicar suposições; não pedir aprovação a cada microdecisão.
- Uma autorização específica pode cobrir ações já descritas, não riscos novos. Se houver risco novo, explicar impacto e pedir decisão específica; continuar apenas o trabalho independente seguro.
- Revisões independentes recebem objetivo, critérios de aceite, escopo e diff/caminhos; não recebem veredito desejado. Achados com evidência e gravidade. Correções simples dentro do escopo podem seguir; sensíveis voltam ao humano.
- Se o revisor/validação exigida estiver indisponível, marcar pendente, nunca simular aprovação. Para tarefas não críticas, o humano pode revisar ou escolher outro avaliador independente.

## Modo de trabalho e rigor

O dev escolhe estudar (sem edição; grill-me se solicitado), implementar junto ou delegar. O risco regula salvaguardas em qualquer modo, não retira a liberdade de escolher. A IA escolhe a busca local/Haiku e capacidades técnicas proporcionais. Planos complexos podem usar dry-run; QA aplica user-qa quando fluxo de usuário relevante; auditoria profunda requer autorização específica.
