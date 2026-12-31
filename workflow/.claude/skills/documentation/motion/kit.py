"""Primitivas comuns dos geradores de motion. Cada gerador define `kit.T` (duração do ciclo, em s) antes de criar animações."""
import math
import sys
from xml.sax.saxutils import escape

T = 24.0
W, H = 1280, 720

BG, RULE, ALT = "#1c2024", "#2e3135", "#212225"
TEXT, MUTED = "#edeef0", "#b0b4ba"
ACCENT, AMBER, GREEN, RED = "#9e7bdc", "#fb923c", "#4ade80", "#f87171"

EO = "cubic-bezier(.16,1,.3,1)"
EIO = "cubic-bezier(.65,0,.35,1)"
EOB = "cubic-bezier(.34,1.56,.64,1)"

css = []
n_anim = [0]


def pct(t):
    return f"{max(0.0, min(T, t)) / T * 100:.3f}%"


def _px(v):
    v = round(v, 2)
    if v == 0:
        return "0"
    return f"{int(v) if v == int(v) else v}px"


def _n(v):
    v = round(v, 3)
    return int(v) if v == int(v) else v


def P(o, tx=0, ty=0, s=1.0, sx=None, e=None):
    sc = f"scale({_n(sx)},1)" if sx is not None else f"scale({_n(s)})"
    d = {"opacity": _n(o), "transform": f"translate({_px(tx)},{_px(ty)}) {sc}"}
    if e:
        d["e"] = e
    return d


def A(pts):
    n_anim[0] += 1
    name = f"a{n_anim[0]}"
    pts = sorted(pts, key=lambda p: p[0])
    if pts[0][0] > 0:
        first = {k: v for k, v in pts[0][1].items() if k != "e"}
        pts.insert(0, (0, first))
    if pts[-1][0] < T:
        last = {k: v for k, v in pts[-1][1].items() if k != "e"}
        pts.append((T, last))
    for a, b in zip(pts, pts[1:]):
        assert b[0] > a[0], (name, a[0], b[0])
    body = ""
    for t, pr in pts:
        decl = ";".join(f"{k}:{v}" for k, v in pr.items() if k != "e")
        if pr.get("e"):
            decl += f";animation-timing-function:{pr['e']}"
        body += f"{pct(t)}{{{decl}}}"
    css.append(f"@keyframes {name}{{{body}}}.{name}{{animation:{name} {T}s linear infinite}}")
    return name


def G(inner, pts, mode, extra=""):
    cls = f"{A(pts)} {mode}" + (f" {extra}" if extra else "")
    return f'<g class="{cls}">{inner}</g>'


def window(t_in, t_out=None, dur=0.5, tx=0, ty=0, s=1.0):
    pts = [(t_in, P(0, tx, ty, s, e=EO)), (t_in + dur, P(1))]
    if t_out is not None:
        pts += [(t_out, P(1, e=EO)), (t_out + 0.25, P(0))]
    return pts


def text(x, y, size, fill, content, weight=400, anchor="start", mono=False, extra=""):
    fam = ' class="mono"' if mono else ""
    return f'<text{fam} x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}"{extra}>{escape(content)}</text>'


def svg_open(title, desc):
    """Cabeçalho do SVG, o painel escuro e um espaço para o <style>; devolve a lista `out` e os índices dos espaços."""
    out = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
        f'<title id="t">{escape(title)}</title>',
        f'<desc id="d">{escape(desc)}</desc>',
        "",
        f'<rect width="{W}" height="{H}" rx="24" fill="{BG}"/>',
        "",
    ]
    return out, 4, 6

def arrow(x1, y1, x2, y2, color=MUTED, w=3):
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - 12 * math.cos(ang), y2 - 12 * math.sin(ang)
    hx1, hy1 = x2 - 14 * math.cos(ang - 0.45), y2 - 14 * math.sin(ang - 0.45)
    hx2, hy2 = x2 - 14 * math.cos(ang + 0.45), y2 - 14 * math.sin(ang + 0.45)
    return (
        f'<path d="M{x1} {y1} L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
        f'<path d="M{x2} {y2} L{hx1:.1f} {hy1:.1f} L{hx2:.1f} {hy2:.1f} Z" fill="{color}"/>'
    )


def pill(x, y, w, h, label, color=ACCENT, size=22, mono=False, weight=600):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h // 2}" fill="{color}" fill-opacity=".14" stroke="{color}" stroke-width="2"/>'
        + text(x + w / 2, y + h / 2 + size * 0.35, size, TEXT, label, weight, "middle", mono)
    )


def box(x, y, w, h, color=ACCENT, op=".10"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{color}" fill-opacity="{op}" stroke="{color}" stroke-width="2"/>'


def pop(inner, t, t_out, mode="rm-show", s=0.6):
    """Entra com leve exagero (`EOB`) e sai em 0,25 s; sem `t_out` fica até o fim do ciclo."""
    pts = [(t, P(0, s=s, e=EOB)), (t + 0.4, P(1))]
    if t_out is not None:
        pts += [(t_out, P(1, e=EO)), (t_out + 0.25, P(0))]
    return G(inner, pts, mode)


def show(inner, t, t_out, mode="rm-show", tx=0, ty=0, dur=0.5):
    return G(inner, window(t, t_out, dur, tx=tx, ty=ty), mode)


def heading(l1, l2, s1, s2, t0, t_out, mode="rm-hide", size=46):
    """Título de duas linhas e legenda de duas linhas, à esquerda do painel."""
    return show(text(80, 296, size, TEXT, l1, 800) + text(80, 296 + size + 10, size, TEXT, l2, 800), t0 + 0.3, t_out, mode, tx=40, dur=0.6) + show(
        text(82, 412, 28, MUTED, s1) + text(82, 448, 28, MUTED, s2), t0 + 1.2, t_out, mode, ty=16, dur=0.6
    )


STAGE = A  # noqa: o palco usa o mesmo A: fade de entrada e de saída do ciclo


def stage(children):
    name = A([(0, P(0)), (0.3, P(1)), (T - 0.6, P(1)), (T, P(0))])
    return f'<g class="{name} stage">' + "".join(children) + "</g>"


def finish(out, style_slot, stage_slot, stage_xml, path):
    out[stage_slot] = stage_xml
    out.append("</svg>")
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
    out[style_slot] = "<style>" + base_css + "".join(css) + reduced + "</style>"
    data = "\n".join(out) + "\n"
    open(path, "w", encoding="utf-8").write(data)
    print("escrito", path, len(data.encode()), "bytes;", n_anim[0], "animações")
