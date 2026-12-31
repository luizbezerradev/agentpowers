---
name: carrossel-instagram-tech
description: Cria carrosséis de Instagram sobre temas técnicos (IA, dev, engenharia) no padrão visual do Luiz: fundo quase preto, bordô #550000, Inter, texto curto e direto, mais a legenda.
---

# Carrossel de Instagram, estilo tech

Use este padrão quando pedirem um carrossel ou post de Instagram sobre tecnologia, IA ou desenvolvimento. Ele foi validado num post já publicado. Siga as regras abaixo e só mude o que o pedido pedir.

## Onde construir

- Use o tipo de artifact **Design**, com um artboard por slide.
- Cada slide mede **1080×1350** (retrato 4:5). Os artboards ficam lado a lado com 80 px de espaço entre eles.
- Nomeie o primeiro artboard `Main.dc.html` e os seguintes `Slide2.dc.html`, `Slide3.dc.html` etc. Dê a cada um um título curto no `canvas.json`, por exemplo "2 · O problema".
- Depois de montar, **olhe o resultado** e corrija o que estiver cortado, sobreposto ou com uma palavra sozinha na última linha.

## Design

### Cores (exatas)

| Uso | Cor |
|---|---|
| Fundo de todos os slides | `#0A0A0A` |
| Bordô (marca) | `#550000` |
| Traço fino em vermelho (círculo, sublinhado) | `#8E1414` |
| Texto principal | `#F4ECE7` |
| Texto secundário | `#9A938F` |
| Contador de slides | `#8A8A8A` |
| Superfície (caixas de código) | `#151515`, com borda `#2A2A2A` |
| Cartão de papel | `#EFE8DF`, com texto `#141010` |

- **Nunca** use bordô como fundo do slide inteiro. O Luiz reprovou.
- **Nunca** use texto bordô sobre o fundo escuro, porque some. O bordô aparece só como preenchimento: marca-texto atrás de uma palavra, quadradinho com número, bloco do link.
- Nada de gradientes, emoji nos slides, sombras coloridas ou cards arredondados genéricos.

### Tipografia

- **Inter** em tudo. Títulos em peso 800, `letter-spacing` entre -0.045em e -0.05em, `line-height` 1.0 a 1.04, tamanho de 88 a 112 px.
- Texto de apoio em Inter 700 (32 a 52 px) ou 400/500 em `#9A938F`.
- Use **JetBrains Mono** só para código, prompt, log e o contador do slide ("2/7", 22 px).
- **Não use** fonte serifada nem fonte de letra de mão. Para o Luiz, as duas deram cara de IA.

### Layout

- Padding de 88 px. A raiz é uma coluna flex com `justify-content: space-between`, para não sobrar um vão vazio no meio.
- O contador fica no canto superior direito. **Não coloque o nome do autor** nos slides.
- Coloque um grão sutil por cima de tudo: `<svg>` com `feTurbulence` (baseFrequency 0.85) em `opacity: 0.06` e `pointer-events: none`.
- Destaque com o marca-texto bordô atrás das palavras-chave: `<span style="background: #550000; padding: 0 12px 4px">`. Use no máximo um por slide.
- Traços feitos à mão (círculo em volta de uma palavra, sublinhado ondulado) em SVG `#8E1414`. Use no máximo um ou dois no carrossel inteiro.
- Varie o elemento visual de cada slide. Prefira coisas reais a ícones: uma caixa com um prompt, um log de terminal, um cartão de papel levemente torto (`rotate(-1.2deg)` com sombra), dois cartões de artigo com seta entre eles.
- Não repita rótulos em todos os slides ("O PROBLEMA", "A SOLUÇÃO"), barras de progresso ou rodapés iguais. Para o Luiz, isso também tem cara de IA.

## Texto

- **Um título curto por slide e no máximo uma linha de apoio.** Sem subtítulos em cascata. O objetivo é que ninguém se canse e saia no meio.
- Português do Brasil coloquial e direto: "tá", "pra", "dá ruim", "comenta aí". Fuja de frases de slide corporativo como "A boa notícia:" ou "Neste post você vai aprender".
- Não invente números, casos ou experiências do autor. Exemplos ilustrativos (um log, por exemplo) precisam parecer exemplo.
- Não escreva "eu criei" ao falar de um produto, a menos que o Luiz peça. Para divulgar, use "acabou de lançar".

## Estrutura (7 slides como base)

1. **Capa com gancho:** uma afirmação forte que contraria o senso comum, legível na miniatura. Ex.: "Você não precisa de um agente mais inteligente. Precisa de um time." Termine com "Arrasta →" pequeno no canto inferior direito.
2. **O problema:** uma situação que o leitor reconhece (ex.: um prompt gigante) e uma frase de consequência com marca-texto.
3. **A ideia central:** título imperativo ("Divida o trabalho.") e um elemento visual concreto.
4. **Onde dá errado:** dois itens no máximo, cada um com um quadradinho bordô numerado, um título grande e uma linha. Termine puxando o próximo slide ("A solução tá no próximo →").
5. **Checklist salvável:** um cartão de papel com 3 ou 4 itens de uma linha e caixinhas marcadas à mão. Embaixo, "Salva esse." com o ícone de salvar.
6. **Ponte para o produto:** liga o tema ao problema que o produto resolve (ex.: o conteúdo está em inglês, com um cartão do artigo original e uma seta para o cartão traduzido).
7. **CTA:** título "Acabou de lançar: o [Produto].", um bloco bordô só com a URL em Inter 800 bem grande e uma pergunta para os comentários ("Qual artigo você quer ler em português? Comenta aí.").

Ajuste o número de slides ao tema, mas mantenha gancho, problema, solução, checklist e CTA.

## Legenda

Entregue a legenda **curta**, num bloco de código pronto para copiar:

```
[Gancho da capa, igual ou quase igual]

Arrasta pro lado 👉

[Uma linha sobre o produto]: [url] (link na bio)

[Pergunta para os comentários]? Comenta aí.

#hashtag1 #hashtag2 #hashtag3
```

- Use 3 a 5 hashtags.
- Lembre que link na legenda não é clicável: a URL vai na bio ou num story.
- Se a divulgação for paga, avise que a marcação certa é **Parceria paga**, nas configurações do post.
