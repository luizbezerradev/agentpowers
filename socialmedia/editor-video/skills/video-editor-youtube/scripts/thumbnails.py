"""Gera 3 thumbnails (1280x720) para teste A/B do YouTube, com o mesmo layout e textos diferentes.

Uso:
  python thumbnails.py --video render.mp4 --variants variants.json --out-dir PASTA [--time 8]

variants.json: lista de 3 variantes:
  {"name": "A", "headline": [["DUAS", "#18181C"], ["COBRANÇAS", "#CF4A4A"]],
   "pill": "em APIs de pagamento", "card": ["Cliente", "API", "Banco"], "chip": ["UNIQUE na chave", "cobrou 1x só ✓"]}
  "card" e "chip" são opcionais. Sem "card", o painel de texto fica sem o desenho.
O quadro do apresentador vem da metade esquerda do vídeo horizontal (960×1080), no instante --time.
"""
import argparse, json, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BOLD = "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"
BG = (250, 249, 246)
PURPLE = (111, 85, 199)
BLUE = (43, 120, 201)
RED = (207, 74, 74)


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def fit(text, maxw, size):
    while ImageFont.truetype(BOLD, size).getlength(text) > maxw:
        size -= 2
    return ImageFont.truetype(BOLD, size)


def grab_frame(video, t, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(video), "-frames:v", "1", str(out)], check=True)
    return Image.open(out).convert("RGB")


def build(variant, frame):
    bg = Image.new("RGB", (1280, 720), BG)
    d = ImageDraw.Draw(bg)
    bg.paste(frame.crop((0, 0, 960, 1080)).resize((640, 720), Image.LANCZOS), (640, 0))
    y = 30
    sizes = [170, 150]
    for i, (text, color) in enumerate(variant["headline"]):
        size = sizes[min(i, 1)]
        f = fit(text, 560, size)
        d.text((60, y), text, font=f, fill=hexrgb(color))
        y += int(size * 1.15)
    if variant.get("card"):
        d.rounded_rectangle([60, 420, 600, 660], radius=22, fill=(255, 255, 255), outline=(220, 222, 230), width=3)
        f_t = ImageFont.truetype(BOLD, 22)
        xs = [90, 260, 430]
        cols = [PURPLE, PURPLE, BLUE]
        for name, x, c in zip(variant["card"], xs, cols):
            d.rounded_rectangle([x, 470, x + 140, 530], radius=12, outline=c, width=4)
            d.text((x + 20, 488), name, font=f_t, fill=c)
        for x0 in (230, 400):
            d.line([x0, 500, x0 + 30, 500], fill=(120, 120, 130), width=4)
            d.polygon([(x0 + 30, 500), (x0 + 20, 492), (x0 + 20, 508)], fill=(120, 120, 130))
        if variant.get("chip"):
            a, b = variant["chip"]
            d.rounded_rectangle([90, 600, 330, 640], radius=16, fill=(238, 234, 250))
            d.text((108, 607), a, font=f_t, fill=PURPLE)
            d.rounded_rectangle([350, 600, 570, 640], radius=16, fill=(251, 234, 234))
            d.text((368, 607), b, font=f_t, fill=RED)
    elif variant.get("pill"):
        f_s = ImageFont.truetype(BOLD, 34)
        w = int(f_s.getlength(variant["pill"])) + 56
        d.rounded_rectangle([60, 470, 60 + w, 530], radius=30, fill=(238, 234, 250))
        d.text((88, 482), variant["pill"], font=f_s, fill=PURPLE)
    return bg


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--video", required=True)
    p.add_argument("--variants", required=True)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--time", type=float, default=8.0)
    a = p.parse_args()
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    variants = json.loads(Path(a.variants).read_text(encoding="utf-8"))
    if len(variants) != 3:
        raise SystemExit("o teste A/B precisa de exatamente 3 variantes")
    frame = grab_frame(a.video, a.time, out / "_frame.png")
    for v in variants:
        img = build(v, frame)
        path = out / f"thumb-{v['name']}.png"
        img.save(path)
        print("gerada:", path)


if __name__ == "__main__":
    main()
