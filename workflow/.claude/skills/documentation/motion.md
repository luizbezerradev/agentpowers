# Motion — o modelo

Um motion é uma animação curta que explica **um processo** na página de documentação. Os modelos são `docs/conceitos/backfill-animacao.svg` (gerado por [`motion/backfill_animacao.py`](motion/backfill_animacao.py)), o do TDD ([`motion/tdd_animacao.py`](motion/tdd_animacao.py)). Faça outros **na mesma pegada**.

## Quando criar

A skill só **propõe**. Quem decide é o usuário, e na dúvida a resposta é **não**: cada motion é um arquivo de cerca de 75 KB mais um gerador versionado, e precisa ser regenerado quando o comportamento muda.

Só se propõe motion quando **todos** os critérios valem:

1. O assunto é um **processo ou uma mudança de estado ao longo do tempo** (antes, durante, depois): migração e backfill, ciclo de vida, fila ou pipeline, passos de aprovação.
2. Texto e tabela explicam mal, porque a **ordem** ou a relação de causa e efeito precisa ser vista.
3. É um conceito que o time lê mais de uma vez ou que quem chega precisa entender, e vai para `docs/conceitos/`, para a visão geral de uma feature ou para uma página de metodologia.
4. Há **dado e exemplo reais** do repositório para usar.
5. O comportamento é **estável**: se muda na próxima sprint, o motion envelhece.

Fica **sem motion**: conteúdo de referência (campos, endpoints, configuração, enums), cadastros simples, correção de bug, mudança pequena, o que uma tabela ou um diagrama estático resolve, comportamento instável e infraestrutura com detalhe sensível. **Nunca** em correção de bug. No máximo **um** por página de conceito.

**Onde a decisão fica registrada:** na conversa ou no plano já existente, se necessário. A skill avalia o comportamento confirmado e pergunta ao usuário antes de criar.

## O que é

- Um **SVG animado**: o movimento é CSS dentro do próprio arquivo. Sem script, sem dependência, sem som.
- Mostrado na página como imagem: `![texto alternativo](nome-animacao.svg)`. O arquivo fica **ao lado da página** que o mostra (`docs/conceitos/` ou `docs/features/<produto>/<conceito>/`) e se chama `<tema>-animacao.svg`. O `sync` do site o copia para `/assets/`.
- **Tamanho:** até 100 KB (o modelo tem 76 KB). Se passar, simplifique as cenas.

## A ficha do motion

| Item | Regra |
|---|---|
| Tela | `viewBox="0 0 1280 720"`, painel com `rx="24"`, **sempre escuro**, nos dois temas do site |
| Cabeçalho | **Nenhum.** A página já tem o dela |
| Duração | 18 a 30 s (o modelo tem 24 s), em loop, com 3 a 5 cenas de pelo menos 3 s. Quando uma cena **percorre uma lista** (um comando por vez), cada item fica **pelo menos 2,5 s** na tela, e o motion pode passar de 30 s, até 60 s. Texto lido em menos que isso passa rápido demais |
| Entrada e saída | fade de 0,3 s ao começar e de 0,6 s ao terminar o ciclo |
| Texto | pt-BR, curto, com **números e exemplos reais** |

As cenas do modelo, para você reaproveitar o que couber (o mínimo é abertura, uma cena do processo e o fechamento). **A ilustração da abertura e a do fechamento não são padrão: nascem do assunto.** A grade de quadrados é do backfill, porque ele preenche linhas. O TDD usa o ciclo Red, Green, Refactor. Desenhe o que representa o processo do seu tema, e não copie a arte de outro motion:

| Cena | O que mostra | O que se move |
|---|---|---|
| Abertura | o título grande, uma frase e uma **ilustração do assunto** (backfill: grade de quadrados; TDD: o ciclo de três etapas) | a ilustração se monta aos poucos (backfill: buracos que se completam; TDD: etapas e setas que aparecem em ordem) |
| O processo, parte 1 | o objeto real (uma tabela) | a mudança de estrutura: coluna nova, `NULL` aparecendo |
| O processo, parte 2 | o mesmo objeto, agora preenchido | uma faixa desce e preenche, com um contador até o número real e uma barra de progresso |
| O que todo X tem | três cartões (título, legenda de duas linhas, mini-arte) | cada cartão entra e a sua arte se move em sequência |
| Fechamento | duas frases, a segunda em roxo, e uma **fileira que resume o processo** (backfill: quadrados; TDD: as etapas ligadas por setas, com a primeira de novo tracejada) | a fileira se completa, item a item |

## Regras visuais

- **Paleta fixa:** fundo `#1c2024`, linhas `#2e3135`, linha alternada `#212225`, texto `#edeef0`, secundário `#b0b4ba`, destaque `#9e7bdc`, simulação ou alerta `#fb923c`, concluído e teste verde `#4ade80`, falha e teste vermelho `#f87171`. Todo par de texto e fundo passa de **4,5:1**; não use `#8b8d98` para texto.
- **Número real tem fonte.** Todo número e exemplo na tela vem do repositório, e a fonte (arquivo e linha) vai no corpo do commit e, quando couber, numa frase da página. A frase da página diz o que o exemplo é, sem afirmar mais do que a fonte registra.
- **Tamanho mínimo, em unidades do `viewBox`:** 22 para legenda e corpo e 20 para mono (cerca de 12 px na largura real da página, 704 px). Títulos entre 44 e 56. Sem sombras.
- **Fontes:** `Inter, system-ui` e `ui-monospace`. Fonte da página não carrega dentro de uma imagem.

## Regras de movimento

- Só `opacity` e `transform`, por `@keyframes`, todos com a duração do ciclo e `linear`; a suavização vai por segmento, com `animation-timing-function` no quadro de partida: saída suave `cubic-bezier(.16,1,.3,1)` e pop com leve exagero `cubic-bezier(.34,1.56,.64,1)`.
- **Uma janela `window(t_in, t_out)` exige `t_in` antes de `t_out`**; o gerador falha se a ordem for inversa, e um elemento com `t_in` depois do fim da cena nunca aparece.
- Entrada de um elemento: 0,5 a 0,6 s. Intervalo entre itens de uma série: 0,07 a 0,1 s. Cruzamento de cenas: 0,25 s.
- **Nada pisca mais de 3 vezes por segundo.** Nada de texto se mexendo enquanto se lê.
- **Contador:** um texto por valor, empilhados, com troca seca de 2 ms. Cruzamento suave deixa um número fantasma por um quadro.
- `*{transform-box:fill-box;transform-origin:center}` e `.bar{transform-origin:left center}`; para tintas em tabela com cantos arredondados, `clip-path`.
- **Movimento reduzido:** em `@media (prefers-reduced-motion:reduce)`, desligue as animações e mostre parada a cena que carrega a ideia, já concluída (classes `rm-show` e `rm-hide`; todo elemento animado declara uma das duas).

## Acessibilidade

`<title>` e `<desc>` no SVG, e na página um texto alternativo que descreve **todas as cenas, em ordem**. O motion é complemento: nada que só ele diga pode faltar no texto da página.

## Como fazer um novo

1. Parta do gerador mais parecido: `backfill_animacao.py` (um objeto que muda, contador, cartões), `tdd_animacao.py` (um painel de testes que passa de vermelho a verde, ciclo em fases), ou `idempotencia_animacao.py` e `concorrencia_animacao.py` (um diagrama de requisições chegando a um recurso, com a cena de falha e a cena de sucesso lado a lado no tempo, e cartões de alternativas). Copie para `motion/<tema>_animacao.py`, importe as primitivas de [`motion/kit.py`](motion/kit.py) (`A`, `P`, `G`, `window`, `text`, a paleta, e os blocos prontos `arrow`, `pill`, `box`, `pop`, `show`, `heading`; o gerador define `kit.T`, a duração do ciclo) e troque o conteúdo das cenas e os tempos. O último já usa `kit.svg_open`, `kit.stage` e `kit.finish` para o cabeçalho, o palco e a escrita do arquivo.
2. Rode `python3 motion/<tema>_animacao.py <pasta-da-página>/<tema>-animacao.svg`.
3. Versione o gerador junto com o motion: sem ele, não dá para atualizar depois.
4. O que se repete entre geradores vai para o `kit.py`; o que é do assunto (a arte, os dados, os tempos) fica no gerador. Ao mexer no `kit.py`, regenere todos os motions e confira que os arquivos não mudaram (`cmp`).

## Verificação (obrigatória, antes de commitar)

1. O XML é válido e toda animação tem elemento, e todo `@keyframes` tem uso.
2. **Contraste** de cada par de texto e fundo, em 4,5:1 ou mais.
3. **Frames:** abra o SVG diretamente no navegador, pause as animações em um instante de cada cena e olhe: nada sobreposto, textos cabem, sem número fantasma, o ciclo recomeça limpo.

   ```js
   document.getAnimations().forEach((a) => { a.pause(); a.currentTime = SEGUNDOS * 1000; });
   ```

4. Na **página real**, a 704 px de largura e nos **dois temas** do site: o texto continua legível.
5. **Movimento reduzido:** aplique as regras do `@media` e confira a cena parada.
6. Tamanho em até 100 KB.

Cole no relatório o que viu em cada passo. Tudo que não tem animação própria dentro de uma cena precisa de uma janela que o esconda fora dela (`window(t_in, t_out)`); sem isso o elemento fica visível o ciclo inteiro.

**Se o site não builda por mudança que não é sua** (arquivo de outra pessoa ou sessão, ainda sem commit), não mexa nela: verifique numa cópia isolada do commit atual, `git worktree add --detach <pasta-em-/home> HEAD`, com os seus arquivos por cima e o `node_modules` copiado com `cp -al` (hard links só funcionam no mesmo dispositivo). Remova a cópia com `git worktree remove --force` ao terminar.

## Atualizar um motion existente

Edite o gerador, regenere o SVG, repita a verificação e commite o gerador e o SVG juntos.
