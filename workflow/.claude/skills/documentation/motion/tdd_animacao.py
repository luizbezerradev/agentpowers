# Uso: python3 tdd_animacao.py <saida.svg> (gera docs/engenharia/metodology/fluxo-de-trabalho/tdd-animacao.svg)
import sys
from xml.sax.saxutils import escape

import kit
from kit import A, G, P, W, H, BG, RULE, TEXT, MUTED, ACCENT, GREEN, RED, EO, EIO, EOB, window, text, css, n_anim

T = kit.T = 26.0

INTRO_END, RED_S, GREEN_S, REF_S, LOOP_S, FIM_S = 2.75, 3.0, 8.0, 12.5, 16.5, 21.5
SCENE_END = {"red": 7.75, "green": 12.25, "ref": 16.25, "loop": 21.25}

ROW_H, ROW0 = 38, 156
PX, PY, PW, PH = 560, 100, 640, 540

CASES = [
    (27, "href relativo vira a URL da página", "f"),
    (28, "href preserva a âncora", "f"),
    (29, "href inexistente é erro", "f"),
    (30, "href absoluto é erro", "f"),
    (31, "https, mailto e âncora: intactos", "p"),
    (32, "href em código não é lido", "p"),
    (33, "href não publicado vira URL do GitHub", "f"),
    (34, "href fora de docs/ vira URL do GitHub", "f"),
    (35, "href com expressão não é lido", "p"),
    (36, "href no começo da linha é conferido", "lf"),
    (37, "vários href na mesma linha", "lp"),
]
FIRST_IN = lambda i: RED_S + 0.6 + 0.12 * i
SWEEP1, SWEEP2, SWEEP3 = (5.4, 7.0), (11.0, 12.2), (14.9, 15.9)
SWEEP4, SWEEP5 = (18.3, 18.9), (20.2, 20.7)
LOOP_IN = {9: 17.6, 10: 17.75}
LOOP_FLIPS = {"fail36": 18.5, "pass37": 18.75, "pass36": 20.45}


def flip1(i):
    return SWEEP1[0] + i * (SWEEP1[1] - SWEEP1[0]) / 8


def flip2(i):
    return SWEEP2[0] + i * (SWEEP2[1] - SWEEP2[0]) / 8


def icon_pending(cx, cy):
    return f'<circle cx="{cx}" cy="{cy}" r="11" fill="none" stroke="{MUTED}" stroke-width="3"/>'


def icon_fail(cx, cy):
    return (
        f'<circle cx="{cx}" cy="{cy}" r="13" fill="{RED}" fill-opacity=".2" stroke="{RED}" stroke-width="2"/>'
        f'<path d="M{cx - 5} {cy - 5} l10 10 M{cx + 5} {cy - 5} l-10 10" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>'
    )


def icon_pass(cx, cy):
    return (
        f'<circle cx="{cx}" cy="{cy}" r="13" fill="{GREEN}" fill-opacity=".2" stroke="{GREEN}" stroke-width="2"/>'
        f'<path d="M{cx - 6} {cy + 1} l4 5 l8 -10" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    )


out = []
add = out.append
add('<?xml version="1.0" encoding="UTF-8"?>')
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">')
add('<title id="t">Como funciona o TDD</title>')
add(
    '<desc id="d">Animação em seis cenas sobre TDD, com um caso real: Red, o teste do critério é escrito e falha (35 testes, 29 passam, '
    "6 falham); Green, o mínimo de código faz os 35 passarem; Refactor, o código é limpo e os testes seguem verdes; o ciclo se repete "
    "quando a revisão acha um furo, e o novo teste falha antes de ser corrigido; no fim, o teste descreve o critério e o código só existe "
    "para fazê-lo passar.</desc>"
)
STYLE_SLOT = len(out)
add("")
add(f'<rect width="{W}" height="{H}" rx="24" fill="{BG}"/>')
stage_slot = len(out)
add("")

def cycle_art(cx, cy, R, nr, t0):
    import math
    nodes = [("Red", RED, -90), ("Green", GREEN, 30), ("Refactor", ACCENT, 150)]
    delta = math.degrees(2 * math.asin((nr + 12) / (2 * R)))
    pt = lambda deg: (cx + R * math.cos(math.radians(deg)), cy + R * math.sin(math.radians(deg)))
    out_ = []
    for k, (label, color, deg) in enumerate(nodes):
        x, y = pt(deg)
        t = t0 + k * 0.4
        lx, ly, anchor = {0: (x, y - nr - 16, "middle"), 1: (x + nr + 16, y + 8, "start"), 2: (x - nr - 16, y + 8, "end")}[k]
        out_.append(G(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{nr}" fill="{color}" fill-opacity=".2" stroke="{color}" stroke-width="3"/>'
            + text(f"{lx:.1f}", f"{ly:.1f}", 26, TEXT, label, 600, anchor),
            window(t, INTRO_END, 0.5, s=0.6), "rm-hide",
        ))
        s0, s1 = deg + delta, deg + 120 - delta
        (x0, y0), (x1, y1) = pt(s0), pt(s1)
        th = math.radians(s1)
        tx_, ty_ = -math.sin(th), math.cos(th)
        px_, py_ = math.cos(th), math.sin(th)
        head = f"M{x1:.1f} {y1:.1f} L{x1 - 16 * tx_ + 9 * px_:.1f} {y1 - 16 * ty_ + 9 * py_:.1f} L{x1 - 16 * tx_ - 9 * px_:.1f} {y1 - 16 * ty_ - 9 * py_:.1f}Z"
        out_.append(G(
            f'<path d="M{x0:.1f} {y0:.1f} A{R} {R} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{MUTED}" stroke-width="3" stroke-linecap="round"/>'
            + f'<path d="{head}" fill="{MUTED}"/>',
            window(t + 0.3, INTRO_END, 0.5), "rm-hide",
        ))
    return "".join(out_)


intro_grid = cycle_art(930, 400, 130, 40, 0.5)
intro_title = G(
    text(80, 392, 150, TEXT, "TDD", 800),
    [(0.0, P(0, tx=40, e=EO)), (0.55, P(1)), (INTRO_END, P(1, e=EO)), (3.0, P(0))], "rm-hide",
)
intro_sub = G(
    text(84, 462, 30, MUTED, "O teste vem primeiro,") + text(84, 502, 30, MUTED, "o código depois"),
    [(0.05, P(0, ty=16, e=EO)), (0.6, P(1)), (INTRO_END, P(1, e=EO)), (3.0, P(0))], "rm-hide",
)


def phase_title(dot, label, sub1, sub2, t0, t_out, mode):
    title = G(
        f'<circle cx="96" cy="186" r="15" fill="{dot}"/>' + text(124, 206, 64, TEXT, label, 800),
        window(t0, t_out, 0.6, tx=40), mode,
    )
    sub = G(text(82, 262, 28, MUTED, sub1) + text(82, 298, 28, MUTED, sub2), window(t0 + 0.6, t_out, 0.6, ty=16), mode)
    return title + sub


def info_card(y, h, label, line1, line2, t0, t_out):
    inner = (
        f'<rect x="80" y="{y}" width="440" height="{h}" rx="18" fill="none" stroke="{RULE}" stroke-width="2"/>'
        + text(104, y + 40, 22, MUTED, label, 400, mono=True)
        + text(104, y + 82, 26, TEXT, line1)
        + text(104, y + 116, 26, TEXT, line2)
    )
    return G(inner, window(t0, t_out, 0.5, ty=20), "rm-hide")


red_left = phase_title(RED, "Red", "Escreve o teste do critério", "e roda: ele precisa falhar", RED_S + 0.3, SCENE_END["red"], "rm-hide")
red_card = info_card(350, 160, "critério de aceite", "href com destino errado", "faz o sync falhar", RED_S + 1.5, SCENE_END["red"])
green_left = phase_title(GREEN, "Green", "Escreve o mínimo de código", "para passar e roda", GREEN_S + 0.3, SCENE_END["green"], "rm-show")
ref_left = phase_title(ACCENT, "Refactor", "Limpa o código sem", "quebrar o verde", REF_S + 0.3, SCENE_END["ref"], "rm-hide")

loop_title = G(
    text(80, 186, 46, TEXT, "O ciclo", 800) + text(80, 242, 46, TEXT, "se repete", 800),
    window(LOOP_S + 0.3, SCENE_END["loop"], 0.6, tx=40), "rm-hide",
)
loop_sub = G(
    text(82, 300, 28, MUTED, "A revisão achou um furo:") + text(82, 336, 28, MUTED, "o teste vem primeiro, de novo"),
    window(LOOP_S + 0.9, SCENE_END["loop"], 0.6, ty=16), "rm-hide",
)
loop_card = info_card(380, 160, "furo achado na revisão", "href no começo da linha", "passava sem conferência", LOOP_S + 1.3, SCENE_END["loop"])
loop_chip = G(
    f'<rect x="80" y="566" width="230" height="40" rx="20" fill="{ACCENT}" fill-opacity=".18" stroke="{ACCENT}"/>' + text(195, 593, 22, TEXT, "ajusta a regex", 500, "middle", True),
    window(19.3, SCENE_END["loop"], 0.4, ty=10), "rm-hide",
)

BAR_W = [260, 180, 200, 240, 150]
code_bars = []
for i, w in enumerate(BAR_W):
    y = 420 + i * 28
    a = GREEN_S + 1.6 + 0.3 * i
    if i == 1:
        pts = [(a, P(0, sx=0, e=EO)), (a + 0.4, P(1, sx=1)), (13.8, P(1, sx=1, e=EIO)), (14.6, P(1, sx=1.35))]
    elif i == 2:
        pts = [(a, P(0, sx=0, e=EO)), (a + 0.4, P(1, sx=1)), (13.8, P(1, sx=1, e=EO)), (14.2, P(0, sx=1))]
    elif i >= 3:
        pts = [(a, P(0, sx=0, e=EO)), (a + 0.4, P(1, sx=1)), (13.8, P(1, sx=1, e=EIO)), (14.6, P(1, ty=-28, sx=1))]
    else:
        pts = [(a, P(0, sx=0, e=EO)), (a + 0.4, P(1, sx=1))]
    code_bars.append(G(f'<rect x="104" y="{y}" width="{w}" height="14" rx="7" fill="{ACCENT}" fill-opacity=".85"/>', pts, "rm-show", "bar"))
code_card = G(
    f'<rect x="80" y="360" width="440" height="206" rx="18" fill="none" stroke="{RULE}" stroke-width="2"/>'
    + text(104, 398, 22, MUTED, "links.mjs", 400, mono=True)
    + "".join(code_bars),
    window(GREEN_S + 1.2, SCENE_END["ref"], 0.5, ty=20), "rm-show",
)

panel_static = [
    f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="22" fill="{BG}" stroke="{RULE}" stroke-width="2"/>',
    f'<rect x="{PX + 1}" y="{PY + 1}" width="{PW - 2}" height="55" rx="21" fill="{ACCENT}" fill-opacity=".10"/>',
    text(PX + 24, PY + 38, 22, MUTED, "links.test.mjs", 600, mono=True),
    text(PX + PW - 24, PY + 38, 22, MUTED, "casos novos", 400, "end"),
    f'<line x1="{PX + 1}" y1="584" x2="{PX + PW - 1}" y2="584" stroke="{RULE}" stroke-width="2"/>',
]

rows = []
for idx, (num, name, kind) in enumerate(CASES):
    y = ROW0 + idx * ROW_H
    cy = y + ROW_H / 2
    cx = PX + 90
    first = idx < 9
    t_in = FIRST_IN(idx) if first else LOOP_IN[idx]
    if kind in ("f", "p"):
        f1 = flip1(idx)
        pend = G(icon_pending(cx, cy), [(f1, P(1)), (f1 + 0.12, P(0))], "rm-hide")
        if kind == "f":
            f2 = flip2(idx)
            fail = G(icon_fail(cx, cy), [(f1, P(0, s=0.5, e=EOB)), (f1 + 0.25, P(1)), (f2, P(1)), (f2 + 0.12, P(0))], "rm-hide")
            ok = G(icon_pass(cx, cy), [(f2, P(0, s=0.5, e=EOB)), (f2 + 0.25, P(1))], "rm-show")
        else:
            fail = ""
            ok = G(icon_pass(cx, cy), [(f1, P(0, s=0.5, e=EOB)), (f1 + 0.25, P(1))], "rm-show")
    elif kind == "lf":
        f1, f2 = LOOP_FLIPS["fail36"], LOOP_FLIPS["pass36"]
        pend = G(icon_pending(cx, cy), [(f1, P(1)), (f1 + 0.12, P(0))], "rm-hide")
        fail = G(icon_fail(cx, cy), [(f1, P(0, s=0.5, e=EOB)), (f1 + 0.25, P(1)), (f2, P(1)), (f2 + 0.12, P(0))], "rm-hide")
        ok = G(icon_pass(cx, cy), [(f2, P(0, s=0.5, e=EOB)), (f2 + 0.25, P(1))], "rm-hide")
    else:
        f1 = LOOP_FLIPS["pass37"]
        pend = G(icon_pending(cx, cy), [(f1, P(1)), (f1 + 0.12, P(0))], "rm-hide")
        fail = ""
        ok = G(icon_pass(cx, cy), [(f1, P(0, s=0.5, e=EOB)), (f1 + 0.25, P(1))], "rm-hide")
    body = (
        f'<line x1="{PX + 1}" y1="{y}" x2="{PX + PW - 1}" y2="{y}" stroke="{RULE}" stroke-width="2"/>'
        + text(PX + 24, cy + 8, 22, MUTED, str(num), 400, mono=True)
        + pend + fail + ok
        + text(PX + 124, cy + 8, 22, TEXT, name)
    )
    rows.append(G(body, [(t_in, P(0, ty=12, e=EO)), (t_in + 0.3, P(1))], "rm-show" if first else "rm-hide"))


def sweep(t0, t1, i0, i1, mode="rm-hide"):
    y = ROW0 + i0 * ROW_H
    ty = (i1 - i0) * ROW_H
    pts = [(t0 - 0.15, P(0, ty=0)), (t0, P(1, ty=0)), (t1, P(1, ty=ty)), (t1 + 0.2, P(0, ty=ty))]
    return G(
        f'<rect x="{PX + 3}" y="{y}" width="{PW - 6}" height="{ROW_H}" rx="6" fill="{ACCENT}" fill-opacity=".14" stroke="{ACCENT}" stroke-opacity=".5" stroke-width="2"/>',
        pts, mode,
    )


def counter(parts, t_in, t_out, mode):
    spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in parts)
    return G(f'<text x="{PX + 24}" y="620" font-size="26" font-weight="700">{spans}</text>', window(t_in, t_out, 0.2), mode)


counters = (
    counter([("35 testes · ", MUTED), ("29 passam", GREEN), (" · ", MUTED), ("6 falham", RED)], 7.1, 12.2, "rm-hide")
    + counter([("35 testes · ", MUTED), ("35 passam", GREEN), (" · 0 falham", MUTED)], 12.25, 18.9, "rm-show")
    + counter([("37 testes · ", MUTED), ("36 passam", GREEN), (" · ", MUTED), ("1 falha", RED)], 18.95, 20.6, "rm-hide")
    + counter([("37 testes · ", MUTED), ("37 passam", GREEN), (" · 0 falham", MUTED)], 20.75, None, "rm-hide")
)
sweeps = (
    sweep(*SWEEP1, 0, 8)
    + sweep(*SWEEP2, 0, 8)
    + sweep(*SWEEP3, 0, 8)
    + sweep(*SWEEP4, 9, 10)
    + sweep(*SWEEP5, 9, 9)
)

panel = G(
    "".join(panel_static) + "".join(rows) + sweeps + counters,
    window(RED_S, SCENE_END["loop"], 0.6, tx=50), "rm-show",
)

fim_l1 = G(text(640, 232, 48, TEXT, "O teste descreve o critério.", 800, "middle"), window(FIM_S + 0.1, None, 0.6, tx=40), "rm-hide")
fim_l2 = G(text(640, 300, 48, ACCENT, "O código só existe para fazê-lo passar.", 800, "middle"), window(FIM_S + 0.8, None, 0.6, tx=40), "rm-hide")
fim_l3 = G(
    text(640, 372, 28, MUTED, "Nunca se muda um teste que já existia", 400, "middle") + text(640, 408, 28, MUTED, "para fazê-lo passar.", 400, "middle"),
    window(FIM_S + 1.6, None, 0.6, ty=16), "rm-hide",
)
fim_chip = G(
    f'<rect x="{(W - 480) / 2}" y="452" width="480" height="48" rx="24" fill="{GREEN}" fill-opacity=".12" stroke="{GREEN}"/>'
    + text(640, 485, 24, GREEN, "38 testes passam · cobertura 100%", 600, "middle"),
    window(FIM_S + 2.2, None, 0.5, ty=10), "rm-hide",
)
PILLS = [("Red", RED, 130, False), ("Green", GREEN, 150, False), ("Refactor", ACCENT, 180, False), ("Red", RED, 130, True)]
ARROW = 50
fx = (W - (sum(w for _, _, w, _ in PILLS) + ARROW * (len(PILLS) - 1))) / 2
fy = 540
parts = []
for k, (label, color, w, ghost) in enumerate(PILLS):
    a = FIM_S + 1.0 + k * 0.35
    box = (
        f'<rect x="{fx}" y="{fy}" width="{w}" height="48" rx="24" fill="none" stroke="{color}" stroke-width="3" stroke-dasharray="8 6"/>'
        if ghost else f'<rect x="{fx}" y="{fy}" width="{w}" height="48" rx="24" fill="{color}" fill-opacity=".2" stroke="{color}" stroke-width="2"/>'
    )
    parts.append(G(box + text(fx + w / 2, fy + 33, 24, TEXT, label, 600, "middle"), window(a, None, 0.4, s=0.7), "rm-hide"))
    fx += w
    if k < len(PILLS) - 1:
        ax = fx + 8
        parts.append(G(
            f'<path d="M{ax} {fy + 24} H{ax + 28}" stroke="{MUTED}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M{ax + 36} {fy + 24} l-10 -8 v16z" fill="{MUTED}"/>',
            window(a + 0.2, None, 0.3), "rm-hide",
        ))
        fx += ARROW
fim_art = "".join(parts)

stage = A([(0, P(0)), (0.3, P(1)), (T - 0.6, P(1)), (T, P(0))])
out[stage_slot] = (
    f'<g class="{stage} stage">'
    + "".join([
        intro_grid, intro_title, intro_sub,
        panel, red_left, red_card, green_left, code_card, ref_left, loop_title, loop_sub, loop_card, loop_chip,
        fim_art, fim_l1, fim_l2, fim_l3, fim_chip,
    ])
    + "</g>"
)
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

data = "\n".join(out) + "\n"
open(sys.argv[1], "w", encoding="utf-8").write(data)
print("escrito", sys.argv[1], len(data.encode()), "bytes;", n_anim[0], "animações")
