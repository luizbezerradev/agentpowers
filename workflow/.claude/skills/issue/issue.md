---
name: issue
description: "Cria uma issue no GitHub a partir de um problema relatado: um estudo breve da codebase (causas e soluções possíveis), título e corpo a partir dos templates de issue do repositório, e preenchimento do board, se o projeto definir um."
argument-hint: "<descrição do problema ou melhoria>"
disable-model-invocation: true
---

Problema relatado: $ARGUMENTS

## 1. Entender o relato e barrar duplicata

Classifique-o como **bug**, **melhoria** ou **tarefa técnica**. Se o relato for ambíguo a ponto
de mudar a investigação, pergunte antes de continuar; caso contrário, assuma e declare a suposição.

**Antes de qualquer estudo, procure uma issue que já trate do mesmo problema** (abertas **e** fechadas):

```bash
gh issue list --state all --limit 30 --search "<palavras-chave>" --json number,title,state,url
gh pr list --state all --limit 20 --search "<palavras-chave>" --json number,title,state,url
```

Rode 2 ou 3 buscas com termos diferentes (o sintoma, o módulo/tela, sinônimos em português) e leia com
`gh issue view <n>` cada candidata plausível; o título sozinho não basta.

- **Mesmo problema (mesmo sintoma ou mesmo objetivo):** **não crie a issue.** Pare, mostre `#n`, título, estado e URL,
  e diga por que é o mesmo problema. Issue fechada: diga se foi resolvida ou descartada e deixe o usuário decidir entre
  reabrir, comentar nela ou, só com o aval explícito dele, abrir uma nova que cite a anterior.
- **Relacionada, mas distinta:** siga e cite-a no corpo (`Relacionada a #n`), dizendo no resumo do passo 4 por que não é duplicata.
- **Nada encontrado:** diga quais buscas rodou e siga.

Repita a busca antes de criar a issue.

## 2. Estudo breve (somente leitura)

Localize o ponto da codebase onde o problema se origina. Seja rápido: o objetivo é uma hipótese fundamentada, não uma
auditoria. Use busca local primeiro e bulk-reader Haiku se a coleta for volumosa. Verifique o contexto da evidência antes de citar. Não altere código.

Produza:
- **Área/serviço afetado**, entre as opções que o template escolhido no passo 3 oferece (se houver).
- **Causas possíveis**, com `path/arquivo.ts:linha`. Marque o que foi **verificado no código** e o que é **hipótese**.
- **Soluções possíveis**, com o trade-off de cada uma e a recomendada.

Se não encontrar a causa, diga isso na issue; nunca invente.

## 3. Template da issue

**Título e corpo vêm dos templates do repositório**, nunca de um padrão desta skill. Leia
`.github/ISSUE_TEMPLATE/` (e `config.yml`, se existir) e escolha o template pelo `name`/`description`/`labels`
que corresponde ao tipo do passo 1. Do template, use:

- `title` e qualquer regra de título descrita no bloco `markdown` (prefixo, formato, tamanho). Uma regra que
  exige uma decisão sua (ex.: qual prefixo) e que o relato não responde: pergunte antes de criar. Nunca copie
  o prefixo de um exemplo.
- `labels`.
- Corpo: para cada campo do `body` que não é `markdown`, nesta ordem, uma seção `### <label>` seguida do
  conteúdo (a opção escolhida, no caso de um dropdown). Preencha todos os campos `required` e o que o estudo do passo 2
  produziu; um campo opcional sem conteúdo é omitido. Escreva no idioma do repositório.

O `gh issue create` não renderiza o formulário, então você monta o corpo no formato acima. Um template em
Markdown (`.md`): use-o como está, e o `gh issue create --template` funciona.

**Issue em branco** só quando o caso **não cabe em nenhum** dos templates, ou quando o repositório não tem
`.github/ISSUE_TEMPLATE/`. Diga ao usuário que nenhum template serve e por quê, siga o `CLAUDE.md` do projeto
para título e corpo e, se ele não disser nada, use um título curto e as seções do passo 2. Na dúvida entre um
template e em branco, use o template.

## 4. Board do projeto (se houver)

Consulte o `CLAUDE.md` e as referências indicadas por ele. Se houver board definido, derive os valores **por raciocínio sobre a complexidade real da demanda, a partir do
que o estudo mostrou**, nunca por uma tabela de condições nem por chute. Os critérios do projeto são a escala de
referência; se o seu raciocínio divergir deles, vale o raciocínio e você diz por quê.

- **Size** — o tamanho da mudança ou do escopo: quanto do sistema a demanda toca (arquivos, módulos, serviços,
  contratos) e o quão grande é o assunto, mesmo quando a entrega é um estudo.
- **Estimate** — o esforço do desenvolvedor, não o tamanho da mudança: ainda vai ter que desenvolver ou só decidir?
  Vai ter que estudar o problema antes? O escopo é grande e exige estudar mais? Causa já localizada e medida pesa
  menos que um diagnóstico por fazer. Issues do mesmo Size podem ter Estimates diferentes.
- **Priority** — quanto a demanda influencia a usabilidade do usuário: quebra o sistema? Dá para usar, mas fica mais
  trabalhoso ou pior? O sistema se mantém? Confirme no código que o sintoma realmente alcança o usuário. Não mede a
  importância para o roadmap nem o contorno interno da equipe.

Mostre ao usuário o resumo (título, área, causa provável, valores do board e a **justificativa de cada valor, ligada
ao que você leu**) e liste as operações propostas. **Aguarde autorização expressa para criar a issue e, quando aplicável, para alterar o board.** Uma confirmação pode cobrir ambas se as duas estiverem descritas. Sem board descrito: pule os passos do board, mostre o resumo (título, área, causa provável)
e aguarde a confirmação do mesmo jeito.

## 5. Criar a issue e preencher o board

Depois da confirmação, **repita a busca do passo 1** (a issue pode ter sido criada enquanto o usuário decidia); se
surgiu uma duplicata, pare como no passo 1. Senão, salve o corpo num arquivo temporário e crie a issue:

```bash
url=$(gh issue create -t "<title>" -l <template labels> -F <file.md>)
```

Com um board definido e a alteração autorizada: obtenha o item da issue (se voltar vazio, espere alguns segundos ou
adicione-o com `gh project item-add`), preencha os campos com `gh project item-edit` usando os ids que o
a política do projeto fornece. Id inexistente: releia `gh project field-list <n> --owner <org> --format json` e use os
atuais. No zsh, mantenha o argumento do `-q` entre aspas (colchetes viram glob).

## 6. Verificar e relatar

Releia a issue (`gh issue view`) e, se houver board, os valores do item via GraphQL (`fieldValues`). Relate a
URL e os valores. Se algo não foi salvo, diga qual campo falhou; não declare sucesso sem a releitura.

Se o projeto definir um padrão de branch ou pasta para a issue, informe os nomes que se aplicam. Não crie branch nem pasta neste comando.
