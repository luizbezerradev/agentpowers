"""Monta a descrição do YouTube no formato do canal, com capítulos calculados a partir das cenas.

Uso:
  python description.py --scenes scenes.json --meta meta.json --out descricao.txt

scenes.json: [{"t": 0.2, "title": "Introdução"}, {"t": 11.7, "title": "O problema"}, ...]
  "t" são os inícios das cenas no vídeo EDITADO (em segundos). O primeiro deve ser 0.
meta.json: {"title": "...", "hook": "...", "points": ["...", "..."], "cta": "...", "hashtags": ["#..", ...]}
"""
import argparse, json
from pathlib import Path


def mmss(t):
    t = int(t)  # trunca: o capítulo começa no segundo em que a cena começa
    return f"{t // 60}:{t % 60:02d}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--scenes", required=True)
    p.add_argument("--meta", required=True)
    p.add_argument("--out", required=True)
    a = p.parse_args()
    scenes = json.loads(Path(a.scenes).read_text(encoding="utf-8"))
    meta = json.loads(Path(a.meta).read_text(encoding="utf-8"))
    if scenes[0]["t"] > 0.5:
        raise SystemExit("o primeiro capítulo precisa começar em 0:00")
    if any(scenes[i + 1]["t"] - scenes[i]["t"] < 10 for i in range(len(scenes) - 1)):
        raise SystemExit("capítulos com menos de 10 s: o YouTube não aceita; junte cenas")
    # Formato: gancho, "Vamos ver:" com os pontos, frase de fechamento, capítulos, chamada final, hashtags
    lines = [meta["hook"], "", "Vamos ver:"]
    lines += meta["points"]
    lines += ["", meta["takeaway"], "", "CAPÍTULOS:"]
    lines += [f"{mmss(s['t'])} {s['title']}" for s in scenes]
    lines += ["", meta["cta"], "", " ".join(meta["hashtags"])]
    Path(a.out).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("descrição gravada em", a.out)


if __name__ == "__main__":
    main()
