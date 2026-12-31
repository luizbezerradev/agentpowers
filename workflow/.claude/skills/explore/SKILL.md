---
name: explore
description: "Investiga código, issue, referências, dependências e impacto sem editar, usando ferramentas locais primeiro e Haiku para leitura volumosa."
---
# Explorar

1. Definir pergunta e limite da busca. Usar `git status --short`, `git ls-files`, Grep/Glob, `git grep -n`, `git diff` e `git log` conforme necessário. Evitar diretórios gerados, dependências e segredos. Consultar ast-grep (`ast-grep --help`) e LSP se instalados; nunca instalá-los sem aprovação.
2. Buscar por símbolos, usos, contratos e testes, em vez de ler pastas completas. Ler contexto suficiente das ocorrências e dependências; abrir arquivo inteiro quando sua semântica o exigir.
3. Se busca local não bastar e houver leitura volumosa, usar Agent com `subagent_type: bulk-reader`. Brief: pergunta, raiz, arquivos/símbolos candidatos, escopo e limite de retorno. Não enviar tokens, credenciais ou arquivos sensíveis. Uma chamada bem delimitada antes de considerar outra. A busca é local mas trechos lidos pelo modelo são processados pelo Claude.
4. Conferir as evidências decisivas no agente principal. Se Haiku não estiver disponível, usar busca local/focalizada; não trocar de provedor nem delegar para modelo caro automaticamente.
5. Entregar mapa curto: fatos com `path:linha`, hipóteses, candidatos afetados, testes existentes, lacunas e próximo passo sugerido. Não editar nem iniciar testes com efeitos colaterais. Se o usuário pediu apenas localização, retornar apenas localização.
