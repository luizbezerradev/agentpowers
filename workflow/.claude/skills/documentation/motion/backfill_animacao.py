# Uso: python3 backfill_animacao.py <saida.svg> (gera docs/conceitos/backfill-animacao.svg)
import random
import sys

import kit
from kit import A, G, P, W, H, BG, RULE, ALT, TEXT, MUTED, ACCENT, AMBER, GREEN, EO, EIO, EOB, window, text, css, n_anim
from xml.sax.saxutils import escape

T = kit.T = 24.0
SOFT = 'fill="#9e7bdc" fill-opacity=".14"'


def money(n):
    return f"{n:,}".replace(",", ".")


out = []
add = out.append

INTRO, MIGRA, PREENCHE, TRES, FIM = 0.0, 3.5, 8.5, 13.0, 19.0
END = {"intro": 3.25, "migra": 8.25, "preenche": 12.75, "tres": 18.75}

ROWS = ["Revisar layout", "Definir escopo", "Validar com o time", "Ajustar textos", "Testar o fluxo", "Publicar versão", "Atualizar docs", "Fechar tarefa"]
NR = len(ROWS)

add('<?xml version="1.0" encoding="UTF-8"?>')
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">')
add("<title id=\"t\">Como funciona um backfill</title>")
add(
    '<desc id="d">Animação em cinco cenas: backfill corrige ou completa dados que já existem; a migração cria a coluna childRank, '
    "vazia (NULL) nos subitens antigos; o backfill preenche cada posição, até 12.843 subitens; todo backfill tem simulação (dryRun), "
    "idempotência e um runbook; o script faz a correção e o runbook diz como e quando.</desc>"
)
STYLE_SLOT = len(out)
add("")  # <style> entra aqui
add(f'<rect width="{W}" height="{H}" rx="24" fill="{BG}"/>')

stage_open = len(out)
add("")  # <g class=stage> entra aqui


rng = random.Random(11)
COLS, GR, S, GAP = 8, 6, 44, 10
GX, GY = 780, 203
hole = [rng.random() < 0.3 for _ in range(COLS * GR)]
n = 3
while sum(hole) < 12:
    hole[n % (COLS * GR)] = True
    n += 5
cells, holes_el = [], []
k = 0
for j in range(GR):
    for i in range(COLS):
        x, y = GX + i * (S + GAP), GY + j * (S + GAP)
        if hole[j * COLS + i]:
            a = 1.0 + k * 0.09
            outline = G(
                f'<rect x="{x}" y="{y}" width="{S}" height="{S}" rx="12" fill="none" stroke="{ACCENT}" stroke-width="3" stroke-dasharray="8 6"/>',
                [(a, P(0.6, e=EO)), (a + 0.2, P(0))], "rm-hide",
            )
            fill = G(
                f'<rect x="{x}" y="{y}" width="{S}" height="{S}" rx="12" fill="{ACCENT}"/>',
                [(a, P(0, s=0.4, e=EOB)), (a + 0.4, P(1, s=1))], "rm-hide",
            )
            holes_el.append(outline + fill)
            k += 1
        else:
            op = round((10 + rng.random() * 14) / 100 * 1.6, 3)
            cells.append(f'<rect x="{x}" y="{y}" width="{S}" height="{S}" rx="12" fill="{ACCENT}" fill-opacity="{op}"/>')

intro_grid = G(
    G("".join(cells) + "".join(holes_el), [(0, P(1, s=1, e=EIO)), (3.5, P(1, s=1.045))], "rm-hide"),
    [(0, P(1)), (END["intro"], P(1, e=EO)), (3.5, P(0))], "rm-hide",
)
intro_title = G(
    text(80, 392, 150, TEXT, "Backfill", 800),
    [(0.0, P(0, tx=40, e=EO)), (0.55, P(1)), (END["intro"], P(1, e=EO)), (3.5, P(0))], "rm-hide",
)
intro_sub = G(
    text(84, 462, 30, MUTED, "Corrige ou completa os") + text(84, 502, 30, MUTED, "dados que já existem"),
    [(0.05, P(0, ty=16, e=EO)), (0.6, P(1)), (END["intro"], P(1, e=EO)), (3.5, P(0))], "rm-hide",
)

TX, TY, TW = 560, 130, 640
HH, RH = 48, 50
COLX = 940
TH = HH + NR * RH

table_static = [f'<clipPath id="tbc"><rect x="{TX}" y="{TY}" width="{TW}" height="{TH}" rx="22"/></clipPath>']
table_static.append(f'<rect x="{TX}" y="{TY}" width="{TW}" height="{TH}" rx="22" fill="{BG}" stroke="{RULE}" stroke-width="2"/>')
table_static.append(f'<rect x="{TX}" y="{TY}" width="{TW}" height="{HH}" fill="{ACCENT}" fill-opacity=".10" clip-path="url(#tbc)"/>')
table_static.append(text(TX + 30, TY + 32, 22, MUTED, "id", 600, mono=True))
table_static.append(text(TX + 120, TY + 32, 22, MUTED, "título", 600, mono=True))
for i, name in enumerate(ROWS):
    y = TY + HH + i * RH
    table_static.append(f'<line x1="{TX + 1}" y1="{y}" x2="{TX + TW - 1}" y2="{y}" stroke="{RULE}" stroke-width="2"/>')
    table_static.append(text(TX + 30, y + 32, 22, MUTED, str(4012 + i), mono=True))
    table_static.append(text(TX + 120, y + 33, 26, TEXT, name))

col_tint = G(
    f'<rect x="{COLX}" y="{TY}" width="{TX + TW - COLX}" height="{TH}" fill="{ACCENT}" fill-opacity=".12" clip-path="url(#tbc)"/>',
    [(MIGRA + 1.0, P(0, e=EO)), (MIGRA + 1.7, P(1))], "rm-show",
)
badge = G(
    f'<rect x="{COLX + 6}" y="{TY + 6}" width="144" height="36" rx="10" fill="{ACCENT}"/>' + text(COLX + 78, TY + 31, 22, BG, "childRank", 700, "middle", True),
    [(MIGRA + 0.9, P(0, s=0.6, e=EOB)), (MIGRA + 1.4, P(1))], "rm-show",
)

null_el, val_el = [], []
for i in range(NR):
    y = TY + HH + i * RH
    a = MIGRA + 1.4 + i * 0.1
    s_i = PREENCHE + 0.7 + i * 0.35
    null_el.append(
        G(
            f'<rect x="{COLX + 20}" y="{y + 6}" width="100" height="38" rx="10" fill="{RULE}"/>' + text(COLX + 70, y + 32, 22, MUTED, "NULL", 400, "middle", True),
            [(a, P(0, e=EO)), (a + 0.4, P(1)), (s_i + 0.1, P(1, e=EO)), (s_i + 0.3, P(0))], "rm-hide",
        )
    )
    val_el.append(
        G(
            f'<rect x="{COLX + 20}" y="{y + 5}" width="68" height="40" rx="12" fill="{ACCENT}" fill-opacity=".28" stroke="{ACCENT}"/>'
            + text(COLX + 54, y + 34, 28, TEXT, str(i + 1), 700, "middle", True),
            [(s_i + 0.15, P(0, s=0.6, e=EOB)), (s_i + 0.55, P(1))], "rm-show",
        )
    )

scan_h = RH
t0, t1 = PREENCHE + 0.5, PREENCHE + 3.5
ty_total = NR * RH
y_a, y_b = PREENCHE + 0.7, PREENCHE + 3.5


def ty_at(t):
    return round(ty_total * (t - y_a) / (y_b - y_a), 2)


scan = G(
    f'<rect x="{TX + 3}" y="{TY + HH}" width="{TW - 6}" height="{scan_h}" fill="{ACCENT}" fill-opacity=".16" stroke="{ACCENT}" stroke-opacity=".6" stroke-width="2"/>',
    [(t0, P(0, ty=0)), (y_a, P(1, ty=0)), (PREENCHE + 3.2, P(1, ty=ty_at(PREENCHE + 3.2))), (t1, P(0, ty=ty_total))], "rm-hide",
)

table = G(
    G(
        "".join(table_static) + col_tint + badge + "".join(null_el) + "".join(val_el) + scan,
        [(MIGRA, P(1, s=1, e=EIO)), (PREENCHE, P(1, s=1.035, e=EIO)), (TRES, P(1, s=1.06))], "rm-show",
    ),
    window(MIGRA, END["preenche"], 0.6, tx=50), "rm-show",
)

migra_title = G(
    text(80, 296, 46, TEXT, "A migração muda", 800) + text(80, 352, 46, TEXT, "a estrutura", 800),
    [(MIGRA + 0.3, P(0, tx=40, e=EO)), (MIGRA + 0.9, P(1)), (END["migra"], P(1, e=EO)), (MIGRA + 5.0, P(0))], "rm-hide",
)
migra_sub = G(
    text(82, 412, 28, MUTED, "Os dados que já existem") + text(82, 448, 28, MUTED, "não mudam sozinhos"),
    [(MIGRA + 1.8, P(0, ty=16, e=EO)), (MIGRA + 2.4, P(1)), (END["migra"], P(1, e=EO)), (MIGRA + 5.0, P(0))], "rm-hide",
)

pre_title = G(
    text(80, 170, 44, TEXT, "O backfill preenche", 800) + text(80, 226, 44, TEXT, "os dados antigos", 800),
    [(PREENCHE + 0.2, P(0, tx=40, e=EO)), (PREENCHE + 0.8, P(1)), (END["preenche"], P(1, e=EO)), (PREENCHE + 4.5, P(0))], "rm-show",
)
c0, c1 = PREENCHE + 0.7, PREENCHE + 3.5
steps = 23
taus = [c0 + j * (c1 - c0) / (steps - 1) for j in range(steps)]
vals = [round(12843 * (1 - (1 - j / (steps - 1)) ** 3)) for j in range(steps)]
vals[-1] = 12843
counter_txt = []
for j in range(steps):
    t_in = PREENCHE + 0.3 if j == 0 else taus[j]
    last = j == steps - 1
    if j:
        pts = [(t_in, P(0)), (t_in + 0.002, P(1))]
    else:
        pts = [(t_in, P(1))]
    if not last:
        pts += [(taus[j + 1], P(1)), (taus[j + 1] + 0.002, P(0))]
    counter_txt.append(G(text(80, 430, 116, ACCENT, money(vals[j]), 700, mono=True), pts, "rm-show" if last else "rm-hide"))
pre_side = G(
    "".join(counter_txt)
    + text(82, 480, 26, MUTED, "subitens ganharam")
    + text(82, 514, 26, MUTED, "uma posição")
    + f'<rect x="80" y="548" width="440" height="12" rx="6" fill="{RULE}"/>'
    + G(f'<rect x="80" y="548" width="440" height="12" rx="6" fill="{ACCENT}"/>', [(c0, P(1, sx=0)), (c1, P(1, sx=1))], "rm-show", "bar"),
    [(PREENCHE + 0.3, P(0, e=EO)), (PREENCHE + 0.7, P(1)), (END["preenche"], P(1, e=EO)), (PREENCHE + 4.5, P(0))], "rm-show",
)

CY, CW, CH = 170, 340, 410
CXS = [80, 470, 860]
CARD_IN = [TRES + 0.8, TRES + 2.0, TRES + 3.2]
AY = CY + 30
BAR_W, BAR_H, BAR_STEP = 190, 26, 40


def bars(ax, cls_pts):
    return "".join(
        f'<rect x="{ax}" y="{AY + i * BAR_STEP}" width="{BAR_W}" height="{BAR_H}" rx="9" {SOFT}/>' + cls_pts(i) for i in range(5)
    )


def band(ax, color, pts):
    return G(
        f'<rect x="{ax - 8}" y="{AY - 6}" width="{BAR_W + 16}" height="38" rx="11" fill="{color}" fill-opacity=".16"/>', pts, "rm-hide"
    )


def card_shell(x, title, tag, cap1, cap2, tin, art):
    chip = ""
    if tag:
        cx = x + 30 + 168
        chip = (
            f'<rect x="{cx}" y="{CY + 252}" width="92" height="32" rx="8" fill="{ACCENT}" fill-opacity=".18"/>'
            + text(cx + 46, CY + 275, 21, TEXT, tag, 500, "middle", True)
        )
    inner = (
        f'<rect x="{x}" y="{CY}" width="{CW}" height="{CH}" rx="24" fill="{BG}" stroke="{RULE}" stroke-width="2"/>'
        + art
        + text(x + 30, CY + 280, 34, TEXT, title, 800)
        + chip
        + text(x + 30, CY + 322, 23, MUTED, cap1)
        + text(x + 30, CY + 352, 23, MUTED, cap2)
    )
    return G(inner, [(tin, P(0, ty=30, e=EO)), (tin + 0.6, P(1)), (END["tres"], P(1, e=EO)), (TRES + 6.0, P(0))], "rm-hide")


x1 = CXS[0]
ax1 = x1 + 30
u = CARD_IN[0]
marks1 = lambda i: G(
    f'<rect x="{ax1}" y="{AY + i * BAR_STEP}" width="{BAR_W}" height="{BAR_H}" rx="9" fill="none" stroke="{AMBER}" stroke-width="3" stroke-dasharray="8 6"/>',
    [(u + 0.7 + 0.325 * i, P(0, e=EO)), (u + 0.9 + 0.325 * i, P(1))], "rm-hide",
)
band1 = band(
    ax1, AMBER,
    [(u + 0.6, P(0, ty=0)), (u + 0.8, P(1, ty=12.3)), (u + 1.9, P(1, ty=147.7)), (u + 2.2, P(0, ty=160))],
)
badge1 = G(
    f'<rect x="{ax1 + 205}" y="{AY + 65}" width="74" height="56" rx="14" fill="none" stroke="{AMBER}" stroke-width="3" stroke-dasharray="8 6"/>'
    + text(ax1 + 242, AY + 106, 38, AMBER, "5", 700, "middle", True),
    [(u + 1.9, P(0, e=EO)), (u + 2.3, P(1))], "rm-hide",
)
card1 = card_shell(x1, "Simulação", "dryRun", "Roda sem gravar e", "conta o que mudaria", CARD_IN[0], bars(ax1, marks1) + band1 + badge1)

x2 = CXS[1]
ax2 = x2 + 30
u = CARD_IN[1]
fills2 = lambda i: G(
    f'<rect x="{ax2}" y="{AY + i * BAR_STEP}" width="{BAR_W}" height="{BAR_H}" rx="9" fill="{ACCENT}"/>',
    [(u + 0.6 + 0.25 * i, P(0, e=EO)), (u + 0.8 + 0.25 * i, P(1))], "rm-hide",
)
band2 = band(
    ax2, ACCENT,
    [
        (u + 0.5, P(0, ty=0)), (u + 0.7, P(1, ty=16)), (u + 1.6, P(1, ty=160)), (u + 1.8, P(0, ty=160)),
        (u + 1.9, P(0, ty=0)), (u + 2.1, P(1, ty=16)), (u + 3.0, P(1, ty=160)), (u + 3.2, P(0, ty=160)),
    ],
)
b5 = G(
    f'<rect x="{ax2 + 205}" y="{AY + 65}" width="74" height="56" rx="14" fill="{ACCENT}" fill-opacity=".28"/>' + text(ax2 + 242, AY + 106, 38, TEXT, "5", 700, "middle", True),
    [(u + 1.7, P(0, e=EO)), (u + 2.1, P(1)), (u + 2.8, P(1, e=EO)), (u + 3.0, P(0))], "rm-hide",
)
b0 = G(
    f'<rect x="{ax2 + 205}" y="{AY + 65}" width="74" height="56" rx="14" fill="{ACCENT}" fill-opacity=".28"/>' + text(ax2 + 242, AY + 106, 38, TEXT, "0", 700, "middle", True),
    [(u + 3.0, P(0, e=EO)), (u + 3.3, P(1))], "rm-hide",
)
card2 = card_shell(x2, "Idempotência", "", "Rodar de novo", "não estraga nada", CARD_IN[1], bars(ax2, fills2) + band2 + b5 + b0)

x3 = CXS[2]
ax3 = x3 + 30
u = CARD_IN[2]
box = f'<rect x="{ax3 + 20}" y="{AY}" width="240" height="186" rx="18" fill="none" stroke="{MUTED}" stroke-opacity=".6" stroke-width="3"/>'
items = ""
for k in range(4):
    cy = AY + 36 + k * 40
    cx = ax3 + 58
    items += f'<circle cx="{cx}" cy="{cy}" r="13" fill="none" stroke="{MUTED}" stroke-width="3"/>'
    items += f'<rect x="{ax3 + 86}" y="{cy - 5}" width="{96 if k % 2 else 124}" height="10" rx="5" {SOFT}/>'
    a = u + 0.5 + 0.55 * k
    items += G(
        f'<circle cx="{cx}" cy="{cy}" r="13" fill="{ACCENT}"/><path d="M{cx - 6} {cy + 1} l5 6 l9 -12" fill="none" stroke="{BG}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>',
        [(a, P(0, s=0.4, e=EOB)), (a + 0.35, P(1, s=1))], "rm-hide",
    )
card3 = card_shell(x3, "Runbook", "", "Diz como e", "quando rodar", CARD_IN[2], box + items)

tres_title = G(
    text(80, 112, 50, TEXT, "O que todo backfill tem", 800),
    [(TRES + 0.1, P(0, tx=40, e=EO)), (TRES + 0.7, P(1)), (END["tres"], P(1, e=EO)), (TRES + 6.0, P(0))], "rm-hide",
)

fim_l1 = G(text(640, 250, 60, TEXT, "O script faz a correção.", 800, "middle"), [(FIM + 0.1, P(0, tx=40, e=EO)), (FIM + 0.7, P(1))], "rm-hide")
fim_l2 = G(text(640, 330, 60, ACCENT, "O runbook diz como e quando.", 800, "middle"), [(FIM + 0.9, P(0, tx=40, e=EO)), (FIM + 1.5, P(1))], "rm-hide")
FS, FG, FN = 44, 12, 12
fx0 = (W - (FN * FS + (FN - 1) * FG)) / 2
fy = 470
sq = []
for k in range(FN):
    x = fx0 + k * (FS + FG)
    a = FIM + 1.4 + k * 0.07
    sq.append(
        G(f'<rect x="{x}" y="{fy}" width="{FS}" height="{FS}" rx="11" fill="none" stroke="{ACCENT}" stroke-width="3" stroke-dasharray="8 6"/>', [(a, P(0.6, e=EO)), (a + 0.2, P(0))], "rm-hide")
        + G(f'<rect x="{x}" y="{fy}" width="{FS}" height="{FS}" rx="11" fill="{ACCENT}"/>', [(a, P(0, s=0.4, e=EOB)), (a + 0.4, P(1))], "rm-hide")
    )
fim_art = G(
    G("".join(sq), [(FIM, P(1, s=1, e=EIO)), (FIM + 4.0, P(1, s=1.03))], "rm-hide"),
    [(FIM, P(0, e=EO)), (FIM + 0.3, P(1))], "rm-hide",
)

stage = A([(0, P(0)), (0.3, P(1)), (T - 0.6, P(1)), (T, P(0))])
out[stage_open] = f'<g class="{stage} stage">'
body = [
    intro_grid, intro_title, intro_sub,
    table, migra_title, migra_sub, pre_title, pre_side,
    tres_title, card1, card2, card3,
    fim_art, fim_l1, fim_l2,
]
out[stage_open] += "".join(body) + "</g>"
add("</svg>")

base_css = (
    "svg{font-family:Inter,'Segoe UI',system-ui,-apple-system,sans-serif}"
    "*{transform-box:fill-box;transform-origin:center}"
    ".mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}"
    ".bar{transform-origin:left center}"
)
reduced = (
    "@media (prefers-reduced-motion:reduce){"
    "*{animation:none!important}"
    ".stage{opacity:1!important}"
    ".rm-hide{opacity:0!important}"
    ".rm-show{opacity:1!important;transform:none!important}"
    "}"
)
out[STYLE_SLOT] = "<style>" + base_css + "".join(css) + reduced + "</style>"

path = sys.argv[1]
data = "\n".join(out) + "\n"
open(path, "w", encoding="utf-8").write(data)
print("escrito", path, len(data.encode()), "bytes;", n_anim[0], "animações")
