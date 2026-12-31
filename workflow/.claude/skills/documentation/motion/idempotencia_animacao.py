# Uso: python3 idempotencia_animacao.py <saida.svg> (gera docs/conceitos/idempotencia-animacao.svg)
# Fonte: docs/conceitos/idempotencia.md (envio do Service Desk, subtarefa de automação, troca de work type).
import sys

import kit
from kit import G, P, BG, RULE, TEXT, MUTED, ACCENT, AMBER, GREEN, EO, arrow, box, heading, pill, pop, show, text, window

T = kit.T = 27.0

INTRO, SA, SB, SC, FIM = 0.0, 3.5, 9.5, 15.5, 22.0
END = {"intro": 3.25, "a": 9.25, "b": 15.25, "c": 21.75}


# Abertura: três pedidos iguais chegam a um único resultado.
art = ""
for k in range(3):
    y = 205 + k * 100
    art += f'<rect x="830" y="{y}" width="72" height="72" rx="16" fill="none" stroke="{ACCENT}" stroke-width="3" stroke-dasharray="8 6"/>'
    art += arrow(914, y + 36, 1040, 360, MUTED, 3)
intro_art = show(art, 0.3, END["intro"], "rm-hide", dur=0.6)
intro_res = pop(f'<rect x="1050" y="300" width="120" height="120" rx="24" fill="{ACCENT}"/>', 1.4, END["intro"], "rm-hide")
intro_title = show(text(80, 392, 96, TEXT, "Idempotência", 800), 0.0, END["intro"], "rm-hide", tx=40, dur=0.6)
intro_sub = show(text(84, 462, 30, MUTED, "Repetir a operação") + text(84, 502, 30, MUTED, "não duplica o efeito"), 0.05, END["intro"], "rm-hide", ty=16, dur=0.6)

# Cena A: a mesma chave devolve o mesmo work item.
PX, PY, PW, PH = 560, 130, 640, 470
frame = f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="22" fill="none" stroke="{RULE}" stroke-width="2"/>'
a = SA
wi = box(960, 240, 210, 240) + text(1065, 335, 28, TEXT, "work item", 800, "middle")
a_wi = show(wi, a + 1.8, END["a"], tx=30)
a_created = pop(pill(1000, 405, 130, 40, "criado", GREEN, 22), a + 2.4, END["a"])
a_row1 = show(text(590, 225, 22, MUTED, "Tentativa 1") + pill(590, 240, 230, 56, "Idempotency-Key", ACCENT, 20, True), a + 0.8, END["a"], tx=-30)
a_arrow1 = show(arrow(830, 268, 954, 268) + text(892, 252, 22, GREEN, "cria", 600, "middle"), a + 1.4, END["a"], tx=-20)
a_row2 = show(text(590, 395, 22, MUTED, "Tentativa 2") + pill(590, 410, 230, 56, "Idempotency-Key", ACCENT, 20, True), a + 3.2, END["a"], tx=-30)
a_arrow2 = show(arrow(830, 438, 954, 438) + text(892, 422, 22, ACCENT, "devolve", 600, "middle"), a + 3.8, END["a"], tx=-20)
a_foot = show(text(590, 560, 22, MUTED, "Mesma chave: devolve o que já existe"), a + 4.6, END["a"], ty=10)
a_panel = G(frame, window(a, END["a"], 0.6, tx=50), "rm-show")
a_title = heading("A chave identifica", "o pedido", "Mesma chave,", "mesmo resultado", a, END["a"], "rm-show")

# Cena B: duas requisições juntas; o índice único decide.
b = SB
gate = (
    f'<rect x="860" y="225" width="24" height="285" rx="8" fill="{AMBER}" fill-opacity=".20" stroke="{AMBER}" stroke-width="2"/>'
    + text(872, 175, 22, TEXT, "índice único", 600, "middle")
    + text(872, 205, 20, MUTED, "UNIQUE", 400, "middle", True)
)
b_frame = G(frame + gate, window(b, END["b"], 0.6, tx=50), "rm-hide")
b_title = heading("E se chegam", "ao mesmo tempo?", "O índice único do", "banco decide quem grava", b, END["b"])
b_pa = show(pill(580, 230, 190, 56, "requisição A"), b + 0.8, END["b"], "rm-hide", tx=-30)
b_pb = show(pill(580, 430, 190, 56, "requisição B"), b + 1.0, END["b"], "rm-hide", tx=-30)
b_arrows = show(arrow(772, 258, 856, 258) + arrow(772, 458, 856, 458), b + 1.6, END["b"], "rm-hide", tx=-20)
b_pass = show(arrow(888, 258, 986, 258, GREEN) + text(937, 242, 22, GREEN, "passa", 600, "middle"), b + 2.6, END["b"], "rm-hide", tx=-20)
b_box = show(box(990, 230, 190, 256) + text(1085, 340, 28, TEXT, "work item", 800, "middle"), b + 2.8, END["b"], "rm-hide", tx=30)
b_chip = pop(pill(995, 383, 180, 44, "gravado por A", GREEN, 22), b + 3.4, END["b"], "rm-hide")
b_refused = pop(
    f'<path d="M820 438 l24 24 m0 -24 l-24 24" stroke="{AMBER}" stroke-width="4" stroke-linecap="round"/>' + text(692, 520, 22, AMBER, "recusada", 600),
    b + 2.6,
    END["b"],
    "rm-hide",
)
b_reread = show(
    f'<path d="M675 490 V548 H1085 V494" stroke="{ACCENT}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    + f'<path d="M1085 488 L1076 502 L1094 502 Z" fill="{ACCENT}"/>'
    + text(880, 590, 22, ACCENT, "relê e devolve o mesmo", 600, "middle"),
    b + 4.0,
    END["b"],
    "rm-hide",
)

# Cena C: três jeitos.
c = SC
CY, CW, CH = 170, 340, 410
CXS = [80, 470, 860]
CARD_IN = [c + 0.8, c + 2.0, c + 3.2]


def card(x, title, cap1, cap2, tin):
    inner = (
        f'<rect x="{x}" y="{CY}" width="{CW}" height="{CH}" rx="24" fill="{BG}" stroke="{RULE}" stroke-width="2"/>'
        + text(x + 30, CY + 280, 34, TEXT, title, 800)
        + text(x + 30, CY + 322, 23, MUTED, cap1)
        + text(x + 30, CY + 352, 23, MUTED, cap2)
    )
    return G(inner, [(tin, P(0, ty=30, e=EO)), (tin + 0.6, P(1)), (END["c"], P(1, e=EO)), (FIM, P(0))], "rm-hide")


x1, x2, x3 = CXS
u1, u2, u3 = CARD_IN
art1 = (
    show(pill(x1 + 50, CY + 40, 240, 52, "Idempotency-Key", ACCENT, 20, True), u1 + 0.5, END["c"], "rm-hide", ty=10)
    + show(arrow(x1 + 170, CY + 100, x1 + 170, CY + 150), u1 + 1.0, END["c"], "rm-hide")
    + show(box(x1 + 100, CY + 158, 140, 70) + text(x1 + 170, CY + 200, 22, TEXT, "work item", 600, "middle"), u1 + 1.4, END["c"], "rm-hide")
)
art2 = (
    show(
        pill(x2 + 35, CY + 40, 130, 52, "execução", ACCENT, 22) + text(x2 + 185, CY + 76, 28, MUTED, "+", 700, "middle") + pill(x2 + 205, CY + 40, 100, 52, "ordem", ACCENT, 22),
        u2 + 0.5,
        END["c"],
        "rm-hide",
        ty=10,
    )
    + show(arrow(x2 + 170, CY + 100, x2 + 170, CY + 150), u2 + 1.0, END["c"], "rm-hide")
    + show(box(x2 + 100, CY + 158, 140, 70) + text(x2 + 170, CY + 200, 22, TEXT, "work item", 600, "middle"), u2 + 1.4, END["c"], "rm-hide")
)
art3 = (
    show(pill(x3 + 70, CY + 40, 200, 52, "já é Bug", ACCENT, 22), u3 + 0.5, END["c"], "rm-hide", ty=10)
    + show(arrow(x3 + 170, CY + 100, x3 + 170, CY + 150), u3 + 1.0, END["c"], "rm-hide")
    + pop(
        f'<circle cx="{x3 + 170}" cy="{CY + 200}" r="38" fill="{GREEN}" fill-opacity=".18" stroke="{GREEN}" stroke-width="3"/>'
        f'<path d="M{x3 + 154} {CY + 201} l11 13 l20 -26" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
        u3 + 1.5,
        END["c"],
        "rm-hide",
    )
)
c_title = show(text(80, 112, 50, TEXT, "Três jeitos de garantir", 800), c + 0.1, END["c"], "rm-hide", tx=40, dur=0.6)
cards = (
    card(x1, "Chave do cliente", "O cliente manda a chave", "no cabeçalho do pedido", u1)
    + card(x2, "Chave do fato", "O próprio fato identifica", "a operação", u2)
    + card(x3, "Já no estado", "Nada a fazer:", "responde sem gravar", u3)
)

# Fechamento.
fim_l1 = show(text(640, 240, 60, TEXT, "Repetir é seguro.", 800, "middle"), FIM + 0.1, None, "rm-hide", tx=40, dur=0.6)
fim_l2 = show(text(640, 320, 52, ACCENT, "A chave decide, o banco garante.", 800, "middle"), FIM + 0.9, None, "rm-hide", tx=40, dur=0.6)
fy = 460
sq = ""
for k in range(3):
    x = 420 + k * 90
    sq += f'<rect x="{x}" y="{fy}" width="56" height="56" rx="14" fill="none" stroke="{ACCENT}" stroke-width="3" stroke-dasharray="8 6"/>'
sq += arrow(700, fy + 28, 790, fy + 28)
fim_row = show(sq, FIM + 1.4, None, "rm-hide")
fim_res = pop(f'<rect x="805" y="{fy - 4}" width="64" height="64" rx="16" fill="{ACCENT}"/>', FIM + 2.4, T + 1, "rm-hide")

out, style_slot, stage_slot = kit.svg_open(
    "Como funciona a idempotência",
    "Animação em cinco cenas: três pedidos iguais chegam a um único resultado; a chave identifica o pedido, e na tentativa 1 o work item é criado "
    "e na tentativa 2, com a mesma chave, o servidor devolve o que já existe; se duas requisições chegam ao mesmo tempo, o índice único do banco "
    "deixa a requisição A gravar, recusa a B, e a B relê e devolve o mesmo work item; três jeitos de garantir, a chave do cliente no cabeçalho "
    "Idempotency-Key, a chave do próprio fato (execução e ordem da ação) e o estado já pedido, que responde sem gravar; repetir é seguro, a chave "
    "decide e o banco garante.",
)
xml = kit.stage(
    [intro_art, intro_res, intro_title, intro_sub, a_panel, a_title, a_row1, a_arrow1, a_wi, a_created, a_row2, a_arrow2, a_foot]
    + [b_frame, b_title, b_pa, b_pb, b_arrows, b_pass, b_box, b_chip, b_refused, b_reread, c_title, cards, art1, art2, art3]
    + [fim_row, fim_res, fim_l1, fim_l2]
)
kit.finish(out, style_slot, stage_slot, xml, sys.argv[1])
