# Uso: python3 concorrencia_animacao.py <saida.svg> (gera docs/conceitos/concorrencia-animacao.svg)
# Fonte: docs/conceitos/concorrencia.md (version do work item, FOR UPDATE do pai, retryOnRankCollision, runWithSerializableRetry).
import sys

import kit
from kit import G, P, BG, RULE, TEXT, MUTED, ACCENT, AMBER, GREEN, EO, arrow, box, heading, pill, pop, show, text, window

T = kit.T = 28.0

SA, SB, SC, FIM = 3.5, 9.5, 15.5, 23.0
END = {"intro": 3.25, "a": 9.25, "b": 15.25, "c": 22.75}

PX, PY, PW, PH = 560, 130, 640, 470
frame = f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="22" fill="none" stroke="{RULE}" stroke-width="2"/>'


def person(x, y, name, line, color=ACCENT):
    return (
        f'<rect x="{x}" y="{y}" width="250" height="110" rx="18" fill="{color}" fill-opacity=".10" stroke="{color}" stroke-width="2"/>'
        + text(x + 24, y + 44, 26, TEXT, name, 800)
        + text(x + 24, y + 84, 22, MUTED, line)
    )


def cross(cx, cy, color=AMBER, r=12):
    return f'<path d="M{cx - r} {cy - r} l{2 * r} {2 * r} m0 {-2 * r} l{-2 * r} {2 * r}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>'


def tick(cx, cy, color=GREEN):
    return f'<path d="M{cx - 10} {cy} l8 10 l15 -20" fill="none" stroke="{color}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'


# Abertura: duas pessoas, o mesmo dado.
art = ""
for k, name in enumerate(("Ana", "Bruno")):
    cy = 250 + k * 200
    art += f'<circle cx="880" cy="{cy}" r="44" fill="none" stroke="{ACCENT}" stroke-width="3"/>' + text(880, cy + 10, 28, TEXT, name[0], 800, "middle")
    art += text(880, cy + 84, 22, MUTED, name, 400, "middle")
    art += arrow(936, cy, 1040, 350, MUTED, 3)
intro_art = show(art, 0.3, END["intro"], "rm-hide", dur=0.6)
intro_res = pop(f'<rect x="1050" y="290" width="120" height="120" rx="24" fill="{ACCENT}"/>', 1.4, END["intro"], "rm-hide")
intro_title = show(text(80, 392, 96, TEXT, "Concorrência", 800), 0.0, END["intro"], "rm-hide", tx=40, dur=0.6)
intro_sub = show(text(84, 462, 30, MUTED, "Duas pessoas mexem") + text(84, 502, 30, MUTED, "no mesmo dado"), 0.05, END["intro"], "rm-hide", ty=16, dur=0.6)

# Item de trabalho do lado direito do painel (cenas A e B).
IX, IY, IW, IH = 900, 170, 270, 270


def item_frame(t0, t_out, mode):
    return show(box(IX, IY, IW, IH) + text(IX + IW / 2, IY + 44, 26, TEXT, "work item", 800, "middle"), t0, t_out, mode, tx=30)


# Cena A: sem cuidado, a última gravação apaga a anterior.
a = SA
a_panel = G(frame, window(a, END["a"], 0.6, tx=50), "rm-hide")
a_title = heading("Sem cuidado,", "a última grava", "A mudança da outra", "pessoa se perde", a, END["a"], "rm-hide")
a_item = item_frame(a + 0.8, END["a"], "rm-hide")


def field(label, y, t0, t1, value, color):
    """Rótulo fixo e um valor que dura de t0 a t1 (None = até o fim da cena)."""
    return show(pill(IX + 25, y + 14, 220, 46, value, color, 22), t0, t1, "rm-hide", ty=8)


a_labels = show(text(IX + 25, 252, 22, MUTED, "Responsável") + text(IX + 25, 362, 22, MUTED, "Descrição"), a + 0.8, END["a"], "rm-hide", tx=30)
a_fields = (
    field("r", 252, a + 1.0, a + 2.8, "—", MUTED)
    + field("r", 252, a + 2.8, a + 4.4, "Ana", GREEN)
    + field("r", 252, a + 4.4, END["a"], "—", AMBER)
    + field("d", 362, a + 1.0, a + 4.4, "texto antigo", MUTED)
    + field("d", 362, a + 4.4, END["a"], "texto novo", GREEN)
)
a_ana = show(person(585, 170, "Ana", "muda o responsável"), a + 1.6, END["a"], "rm-hide", tx=-30)
a_bruno = show(person(585, 330, "Bruno", "muda a descrição"), a + 1.8, END["a"], "rm-hide", tx=-30)
a_s1 = show(arrow(838, 225, 896, 225), a + 2.4, END["a"], "rm-hide", tx=-20)
a_s2 = show(arrow(838, 385, 896, 385), a + 3.8, END["a"], "rm-hide", tx=-20)
a_lost = show(text(590, 520, 22, AMBER, "A mudança de Ana se perdeu.", 600), a + 4.8, END["a"], "rm-hide", ty=10)

# Cena B: com versão, só grava quem leu a versão atual. É a cena que fica parada com movimento reduzido.
b = SB
b_panel = G(frame, window(b, END["b"], 0.6, tx=50), "rm-show")
b_title = heading("A versão evita", "o conflito", "Só grava quem tem", "a versão atual", b, END["b"], "rm-show")
b_item = item_frame(b + 0.8, END["b"], "rm-show")
b_v1 = show(text(IX + IW / 2, IY + 150, 26, TEXT, "version N", 700, "middle", True), b + 1.0, b + 2.8, "rm-hide", ty=8)
b_v2 = show(text(IX + IW / 2, IY + 150, 26, GREEN, "version N + 1", 700, "middle", True), b + 2.8, END["b"], "rm-show", ty=8)
b_saved = pop(pill(IX + 55, IY + 190, 160, 44, "gravado", GREEN, 22), b + 3.0, END["b"], "rm-show")
b_ana = show(person(585, 170, "Ana", "lê version N"), b + 1.6, END["b"], "rm-show", tx=-30)
b_bruno = show(person(585, 330, "Bruno", "lê version N"), b + 1.8, END["b"], "rm-show", tx=-30)
b_s1 = show(arrow(838, 225, 896, 225, GREEN) + text(867, 205, 22, GREEN, "salva", 600, "middle"), b + 2.4, END["b"], "rm-show", tx=-20)
b_s2 = show(arrow(838, 385, 896, 385, AMBER), b + 3.8, END["b"], "rm-show", tx=-20)
b_no = pop(cross(867, 385) + text(700, 472, 22, AMBER, "recusado", 600, "middle"), b + 4.0, END["b"], "rm-show")
b_msg = show(
    f'<rect x="590" y="492" width="6" height="68" rx="3" fill="{AMBER}"/>'
    + text(612, 516, 22, TEXT, "Este work item foi atualizado por outra")
    + text(612, 548, 22, TEXT, "pessoa. Recarregue e tente novamente."),
    b + 4.6,
    END["b"],
    "rm-show",
    ty=10,
)

# Cena C: quatro jeitos.
c = SC
CY, CW, CH = 170, 270, 410
CXS = [70, 370, 670, 970]
UIN = [c + 0.7, c + 1.8, c + 2.9, c + 4.0]
c_title = show(text(80, 112, 50, TEXT, "Quatro jeitos de evitar o conflito", 800), c + 0.1, END["c"], "rm-hide", tx=40, dur=0.6)


def card(x, title, cap1, cap2, tin):
    inner = (
        f'<rect x="{x}" y="{CY}" width="{CW}" height="{CH}" rx="24" fill="{BG}" stroke="{RULE}" stroke-width="2"/>'
        + text(x + 25, CY + 280, 32, TEXT, title, 800)
        + text(x + 25, CY + 322, 22, MUTED, cap1)
        + text(x + 25, CY + 352, 22, MUTED, cap2)
    )
    return G(inner, [(tin, P(0, ty=30, e=EO)), (tin + 0.6, P(1)), (END["c"], P(1, e=EO)), (FIM, P(0))], "rm-hide")


x1, x2, x3, x4 = CXS
u1, u2, u3, u4 = UIN
art1 = (
    show(pill(x1 + 30, CY + 50, 70, 52, "N", ACCENT, 22, True) + arrow(x1 + 108, CY + 76, x1 + 138, CY + 76) + pill(x1 + 146, CY + 50, 90, 52, "N + 1", GREEN, 22, True), u1 + 0.5, END["c"], "rm-hide", ty=10)
    + show(pill(x1 + 30, CY + 140, 70, 52, "N", ACCENT, 22, True) + arrow(x1 + 108, CY + 166, x1 + 138, CY + 166) + cross(x1 + 172, CY + 166), u1 + 1.2, END["c"], "rm-hide", ty=10)
)
lock = (
    f'<rect x="{x2 + 100}" y="{CY + 100}" width="70" height="60" rx="12" fill="{ACCENT}" fill-opacity=".28" stroke="{ACCENT}" stroke-width="3"/>'
    f'<path d="M{x2 + 117} {CY + 100} v-16 a18 18 0 0 1 36 0 v16" fill="none" stroke="{ACCENT}" stroke-width="4" stroke-linecap="round"/>'
    f'<circle cx="{x2 + 135}" cy="{CY + 130}" r="7" fill="{TEXT}"/>'
)
wait = "".join(f'<rect x="{x2 + 55 + k * 60}" y="{CY + 190}" width="40" height="28" rx="9" fill="none" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="6 5"/>' for k in range(3))
art2 = show(lock, u2 + 0.5, END["c"], "rm-hide", ty=10) + show(wait, u2 + 1.3, END["c"], "rm-hide", ty=10)
art3 = (
    show(pill(x3 + 30, CY + 50, 90, 52, "B", AMBER, 22) + cross(x3 + 160, CY + 76), u3 + 0.5, END["c"], "rm-hide", ty=10)
    + show(arrow(x3 + 75, CY + 110, x3 + 75, CY + 150), u3 + 1.0, END["c"], "rm-hide")
    + show(pill(x3 + 30, CY + 158, 90, 52, "B", GREEN, 22) + tick(x3 + 160, CY + 184), u3 + 1.4, END["c"], "rm-hide", ty=10)
)
art4 = (
    show(pill(x4 + 18, CY + 50, 52, 52, "1", AMBER, 22, True) + pill(x4 + 102, CY + 50, 52, 52, "2", AMBER, 22, True) + pill(x4 + 206, CY + 50, 52, 52, "3", GREEN, 22, True), u4 + 0.5, END["c"], "rm-hide", ty=10)
    + show(
        f'<rect x="{x4 + 76}" y="{CY + 72}" width="20" height="8" rx="4" fill="{MUTED}"/><rect x="{x4 + 160}" y="{CY + 72}" width="40" height="8" rx="4" fill="{MUTED}"/>'
        + text(x4 + 86, CY + 140, 20, MUTED, "25 ms", 400, "middle", True)
        + text(x4 + 180, CY + 140, 20, MUTED, "50 ms", 400, "middle", True),
        u4 + 1.2,
        END["c"],
        "rm-hide",
        ty=10,
    )
)
cards = (
    card(x1, "Versão", "Grava só se a", "versão não mudou", u1)
    + card(x2, "Trava", "Uma de cada vez,", "as outras esperam", u2)
    + card(x3, "Índice único", "Colidiu: repete", "em até 3 vezes", u3)
    + card(x4, "Repetir", "O banco desistiu:", "até 3 tentativas", u4)
)

# Fechamento.
fim_l1 = show(text(640, 240, 56, TEXT, "O banco decide quem grava primeiro.", 800, "middle"), FIM + 0.1, None, "rm-hide", tx=40, dur=0.6)
fim_l2 = show(text(640, 320, 52, ACCENT, "Quem chegou depois tenta de novo.", 800, "middle"), FIM + 0.9, None, "rm-hide", tx=40, dur=0.6)
fy = 460
fim_row = show(
    pill(330, fy, 110, 56, "A", GREEN, 24) + tick(475, fy + 28) + pill(530, fy, 110, 56, "B", AMBER, 24) + cross(675, fy + 28) + arrow(710, fy + 28, 770, fy + 28) + pill(780, fy, 110, 56, "B", GREEN, 24) + tick(925, fy + 28),
    FIM + 1.5,
    None,
    "rm-hide",
)

out, style_slot, stage_slot = kit.svg_open(
    "Como funciona a concorrência",
    "Animação em cinco cenas: duas pessoas, Ana e Bruno, mexem no mesmo dado; sem cuidado, Ana muda o responsável, depois Bruno grava a "
    "descrição com a cópia antiga e a mudança de Ana se perde; com a versão do registro, Ana e Bruno leem a version N, Ana grava e a version "
    "passa a N mais 1, e a gravação de Bruno é recusada com a mensagem de que o work item foi atualizado por outra pessoa; quatro jeitos de "
    "evitar o conflito, a versão, a trava da linha, o índice único com nova tentativa em até 3 vezes e a repetição da transação em até 3 "
    "tentativas, com esperas de 25 ms e 50 ms; o banco decide quem grava primeiro, e quem chegou depois tenta de novo.",
)
xml = kit.stage(
    [intro_art, intro_res, intro_title, intro_sub, a_panel, a_title, a_item, a_labels, a_fields, a_ana, a_bruno, a_s1, a_s2, a_lost]
    + [b_panel, b_title, b_item, b_v1, b_v2, b_saved, b_ana, b_bruno, b_s1, b_s2, b_no, b_msg]
    + [c_title, cards, art1, art2, art3, art4, fim_row, fim_l1, fim_l2]
)
kit.finish(out, style_slot, stage_slot, xml, sys.argv[1])
