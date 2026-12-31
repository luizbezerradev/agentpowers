---
name: video-editor-youtube
description: Edita um vídeo falado (gravação de celular ou webcam) para YouTube no formato horizontal 16:9, com o apresentador à esquerda e motion explicativo à direita, sincronizado com a fala. Entrega o vídeo renderizado, 3 títulos, 3 thumbnails para teste A/B e a descrição com capítulos. Use quando pedirem edição de vídeo para YouTube, cortes de pausas e gagueiras, motion design sincronizado com a fala, thumbnails para teste A/B ou descrição com capítulos.
---

# Edição de vídeo para YouTube (horizontal)

Gera o modelo de edição do vídeo "Idempotência × Concorrência": cortes de silêncio, retakes e hesitações removidos; apresentador enquadrado à esquerda; painel de motion à direita com cenas ancoradas aos marcos da fala; áudio tratado; render em MP4 1920×1080, H.264/AAC, 25 fps.

Entrega ao final:
1. Vídeo final: `<pasta>/video-final.mp4`
2. Três títulos: `<pasta>/titulos.txt`
3. Três thumbnails para teste A/B: `<pasta>/thumbs/thumb-A.png`, `thumb-B.png`, `thumb-C.png`
4. Descrição com capítulos: `<pasta>/descricao.txt`

Não termine só com roteiro ou prévia: o trabalho só está pronto com o MP4 renderizado.

## Pré-requisitos

- FFmpeg e FFprobe no PATH (`sudo pacman -S ffmpeg` no Arch/CachyOS).
- Node.js, para o HyperFrames (`npx hyperframes` ou o `plugin-cli.mjs` da skill `hyperframes`).
- Python 3 com ambiente próprio:
  ```
  python3 -m venv <pasta>/venv
  <pasta>/venv/bin/pip install faster-whisper pillow numpy
  ```
- Fonte DejaVu Sans Bold em `/usr/share/fonts/TTF/` (usada nas thumbnails).

Siga o contrato do HyperFrames da skill `hyperframes` ao editar a composição: `check` sem erros, timeline registrada, sem `Date.now`, sem aleatoriedade, sem CSS filters no vídeo.

## Fluxo

### 1. Pasta de trabalho
Crie `<pasta>/` com `scripts/`, `work/`, `hf/assets/`. Copie `scripts/*.py` desta skill para `<pasta>/scripts/` se preferir, ou rode direto daqui.

### 2. Análise e cortes
```
<pasta>/venv/bin/python scripts/pipeline.py --source VIDEO --work <pasta>/work audio transcribe silences cuts
```
Depois leia `work/words.json` (palavras com tempos). Identifique **refações**: trechos em que o apresentador recomeça a frase, repete palavras, diz "Nesse caso," e para, ou repete o fechamento. Para cada um, escreva `[inicio, fim]` em segundos do original num `retakes.json`. Mantenha só a versão que está completa. Use `--retakes retakes.json` nas etapas `cuts` e `presenter`.

Limite da detecção automática: hesitações isoladas ("ããn", "é", "e") e gagueiras curtas costumam sair coladas em palavras vizinhas no Whisper. Não tente remover por tempo de palavra. Confira na transcrição e marque como refação o que você identificar; o resto, diga ao usuário que pode ter sobrado.

### 3. Apresentador
```
<pasta>/venv/bin/python scripts/pipeline.py --source VIDEO --work <pasta>/work --retakes retakes.json presenter
```
Confira o enquadramento num quadro (`ffmpeg -ss 8 -i work/presenter.mp4 -frames:v 1 check.png`). Se o rosto sair cortado, ajuste o `crop=960:1080:0:300` em `pipeline.py` (o `y` define a altura do topo do recorte).

### 4. Marcos de fala e tempos
Escreva `cues.json` no formato `{"nome": segundo_no_original}` com os momentos de cada explicação (por exemplo, o início de cada frase-chave). Depois:
```
<pasta>/venv/bin/python scripts/pipeline.py --source VIDEO --work <pasta>/work --retakes retakes.json --cues-file cues.json cues
```
O resultado em `work/cues.json` já está no tempo do vídeo editado. Use esses tempos para entrar e sair as animações.

### 5. Composição do motion (HyperFrames)
Copie `template/` para `<pasta>/hf/`. Ajuste `index.html`:
- `data-duration` do root e do vídeo: a duração de `work/cutlist.json` (campo `duration`).
- Um `<video>` com o `presenter.mp4`, `data-has-audio="true"`, na metade esquerda (960×1080).
- Cenas (`class="clip"`) na metade direita, cada uma com `data-start` e `data-duration` em segundos do vídeo editado, sem sobreposição. Cubra o tempo todo com cenas.
- Textos, cards e fluxos na paleta do canal: roxo para conceitos, azul para soluções, vermelho para erros, fundo claro. Animações com `gsap`, sempre com `fromTo` e posições em segundos do vídeo editado.
- Para mudar os tempos das animações, use os valores de `work/cues.json`, não os do original.

Depois:
```
npx hyperframes check --json        # dentro de <pasta>/hf: zero erros
npx hyperframes snapshot --at 10,30,60,120,200,280 --no-end -o <pasta>/work/snaps --json
npx hyperframes render --output <pasta>/work/render.mp4 --fps 25 --quality high --crf 18 --quiet
```
Olhe os quadros do snapshot antes de renderizar. Corrija painéis vazios, textos cortados e animações fora de hora.

Cenas com fade-in e fade-out de `.in` precisam de tempos já convertidos: não aplique o mapeamento duas vezes.

### 6. Vídeo final
Copie `work/render.mp4` para `<pasta>/video-final.mp4`. Confirme a duração e o áudio:
```
ffprobe -v error -show_entries format=duration:stream=codec_type,width,height -of default=nw=1 video-final.mp4
```

### 7. Três thumbnails para teste A/B
Escreva `variants.json` com 3 variantes. Cada variante muda **uma** coisa: o texto da promessa (A: problema/curiosidade, B: número ou resultado, C: conceito). Mantenha o mesmo quadro do apresentador e o mesmo layout, para o teste medir o texto. Use `template/variants-example.json` como ponto de partida.
```
<pasta>/venv/bin/python scripts/thumbnails.py --video video-final.mp4 --variants variants.json --out-dir <pasta>/thumbs --time 8
```
Olhe as três imagens antes de entregar. O texto precisa caber e ser legível em tamanho pequeno.

### 8. Três títulos
Escreva três títulos em `titulos.txt`, uma linha cada, até 70 caracteres, em português, cada um com uma promessa diferente, alinhados às thumbnails A, B e C. Evite clickbait que a fala não entrega, porque o YouTube mede retenção e o título falso derruba a métrica.

### 9. Descrição com capítulos
Escreva `scenes.json` com o início de cada cena **no vídeo editado** (campo `t`), começando em 0, e `meta.json` como em `template/meta-example.json`. Depois:
```
<pasta>/venv/bin/python scripts/description.py --scenes scenes.json --meta meta.json --out descricao.txt
```
O script recusa capítulos com menos de 10 segundos, porque o YouTube não os reconhece.

### 10. Entrega
Mostre ao usuário os caminhos de: vídeo, três títulos, três thumbnails e descrição. Diga qual título e thumbnail você recomenda para começar, e por quê. Lembre que o teste A/B de miniaturas e títulos depende do recurso de teste no YouTube Studio, que nem todo canal tem; o usuário precisa verificar isso no próprio canal.

## Regras de edição

- Não acelere a fala para reduzir a duração.
- Preserve pausas naturais: pausas acima de 0,45 s viram cerca de 0,3 s.
- Não remova palavras ou frases que mudam o sentido. Refação é a versão que sobrou, não a que você acha mais bonita.
- O áudio precisa de tratamento leve: a cadeia em `pipeline.py` é o padrão validado.
- Não copie elementos visuais de outros canais. A referência de estilo serve de inspiração para hierarquia e ritmo, não para cópia.

## Solução de problemas

- `check` reclama de sobreposição: ajuste `data-start` das cenas para que nenhuma se sobreponha.
- Vídeo sem áudio: confira o `data-has-audio="true"` e se o `presenter.mp4` tem faixa de áudio (`ffprobe`).
- Fonte não encontrada nas thumbnails: troque o caminho de `BOLD` em `thumbnails.py` pela fonte do sistema.
- Transcrição muito lenta: o modelo `small` roda em CPU, uns minutos para 8 min de vídeo. Não troque de modelo sem necessidade.
