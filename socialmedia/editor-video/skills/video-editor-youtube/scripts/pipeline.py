"""Edição de vídeo falado para YouTube (horizontal 16:9): transcrição, cortes e preparo do apresentador.

Uso:
  python pipeline.py --source VIDEO --work PASTA [--retakes retakes.json] [--start 0.6] [--end FIM] <etapa...>
Etapas (ou "all"): audio transcribe silences cuts presenter cues

Entradas:
  --source   vídeo original (qualquer formato que o FFmpeg leia)
  --work     pasta de trabalho (cria work/ dentro dela se necessário)
  --retakes  JSON com lista de [inicio, fim] em segundos do original, trechos de refação a remover
  --start/--end  limites úteis do original (padrão: começo do áudio e fim do vídeo)

Saídas em --work:
  audio16k.wav, words.json, sil25.txt, cutlist.json, cues.json, presenter.mp4
Requer: FFmpeg/FFprobe no PATH, e o Python com faster-whisper e numpy (ver SKILL.md).
"""
import argparse, json, re, subprocess, sys, wave
from pathlib import Path
import numpy as np

# Marcos de fala (segundos do original) para sincronizar o motion. Edite para o seu roteiro.
CUES = {}


def run(cmd):
    subprocess.run(cmd, check=True)


def ffprobe_duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", str(path)], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def step_audio(a):
    run(["ffmpeg", "-v", "error", "-y", "-i", a.source, "-vn", "-ac", "1", "-ar", "16000",
         str(a.work / "audio16k.wav")])


def step_transcribe(a):
    from faster_whisper import WhisperModel
    w = wave.open(str(a.work / "audio16k.wav"))
    audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    model = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(audio, language="pt", word_timestamps=True, vad_filter=False,
                               initial_prompt="Ããn, ããã, ahn, hum, é, né, tipo, então, eh, ai, a gente, a gente")
    words = [{"w": x.word.strip(), "s": round(x.start, 2), "e": round(x.end, 2), "p": round(x.probability, 2)}
             for s in segs for x in (s.words or [])]
    (a.work / "words.json").write_text(json.dumps(words, ensure_ascii=False), encoding="utf-8")
    print("palavras:", len(words))


def step_silences(a):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(a.work / "audio16k.wav"), "-af",
                          "silencedetect=noise=-35dB:d=0.25", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = re.findall(r"silence_start: ([\d.]+)", out)
    ends = re.findall(r"silence_end: ([\d.]+)", out)
    (a.work / "sil25.txt").write_text("\n".join(f"{s} {e}" for s, e in zip(starts, ends)) + "\n")
    print("silêncios:", len(starts))


def step_cuts(a):
    sil = [tuple(map(float, l.split())) for l in (a.work / "sil25.txt").read_text().splitlines() if l.strip()]
    end = a.end if a.end else ffprobe_duration(a.source)
    retakes = json.loads(Path(a.retakes).read_text()) if a.retakes else []
    KEEP_PAUSE = 0.30  # pausas > 0,45 s viram ~0,30 s
    cuts = []
    for s, e in sil:
        if s < a.start or e > end:
            continue
        if e - s >= 0.45:
            cuts.append((s + KEEP_PAUSE / 2, e - KEEP_PAUSE / 2))
    cuts += [tuple(r) for r in retakes]
    cuts.sort()
    merged = []
    for x, y in cuts:
        if merged and x <= merged[-1][1] + 0.01:
            merged[-1] = (merged[-1][0], max(merged[-1][1], y))
        else:
            merged.append((x, y))
    keep, cur = [], a.start
    for x, y in merged:
        if x > cur:
            keep.append((round(cur, 3), round(x, 3)))
        cur = max(cur, y)
    if cur < end:
        keep.append((round(cur, 3), round(end, 3)))
    segs, out_t = [], 0.0
    for x, y in keep:
        segs.append({"src": [x, y], "out": [round(out_t, 3), round(out_t + y - x, 3)]})
        out_t += y - x
    (a.work / "cutlist.json").write_text(json.dumps({"segments": segs, "duration": round(out_t, 3)}, indent=1))
    print(f"trechos: {len(segs)}  duração final: {out_t:.2f}s")


def _presenter_filter(segs):
    parts, labels = [], []
    for i, s in enumerate(segs):
        x, y = s["src"]
        parts.append(f"[0:v]trim=start={x}:end={y},setpts=PTS-STARTPTS[v{i}]")
        parts.append(f"[0:a]atrim=start={x}:end={y},asetpts=PTS-STARTPTS[a{i}]")
        labels.append(f"[v{i}][a{i}]")
    parts.append("".join(labels) + f"concat=n={len(segs)}:v=1:a=1[cv][ca]")
    # 540x960 -> 960x1706, recorte 960x1080 centrado no rosto (ajuste o y se o enquadramento sair diferente)
    parts.append("[cv]scale=960:1706:flags=lanczos,crop=960:1080:0:300,hqdn3d=1.2:1.2:3:3,"
                 "eq=contrast=1.04:brightness=0.02:saturation=1.04,unsharp=5:5:0.5,fps=25,format=yuv420p[vout]")
    parts.append("[ca]highpass=f=90,afftdn=nf=-25,equalizer=f=250:t=q:w=1:g=-2,"
                 "equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=10:release=200:makeup=3,"
                 "loudnorm=I=-16:TP=-1.5:LRA=9,aformat=channel_layouts=stereo:sample_rates=48000[aout]")
    return ";\n".join(parts)


def step_presenter(a):
    segs = json.loads((a.work / "cutlist.json").read_text())["segments"]
    fc = a.work / "filter_presenter.txt"
    fc.write_text(_presenter_filter(segs))
    run(["ffmpeg", "-v", "error", "-y", "-i", a.source, "-filter_complex", fc.read_text(),
         "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
         "-pix_fmt", "yuv420p", "-g", "25", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
         str(a.work / "presenter.mp4")])
    print("apresentador:", a.work / "presenter.mp4")


def _out_of(segs, t):
    for s in segs:
        x, y = s["src"]
        if x <= t <= y:
            return s["out"][0] + (t - x)
    for s in segs:
        if s["src"][0] > t:
            return s["out"][0]
    return segs[-1]["out"][1]


def step_cues(a):
    """Converte os marcos de fala (original) em tempos do vídeo editado."""
    segs = json.loads((a.work / "cutlist.json").read_text())["segments"]
    cues = json.loads(Path(a.cues_file).read_text()) if a.cues_file else CUES
    res = {k: round(_out_of(segs, v), 2) for k, v in cues.items()}
    (a.work / "cues.json").write_text(json.dumps(res, indent=1))
    for k, v in res.items():
        print(f"{k:16s} {v}")


STEPS = {"audio": step_audio, "transcribe": step_transcribe, "silences": step_silences,
         "cuts": step_cuts, "presenter": step_presenter, "cues": step_cues}

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("steps", nargs="+", help="etapas ou 'all'")
    p.add_argument("--source", required=True)
    p.add_argument("--work", required=True)
    p.add_argument("--retakes", help="JSON com [[inicio, fim], ...] do original")
    p.add_argument("--cues-file", help="JSON {nome: segundo_no_original} com os marcos de fala")
    p.add_argument("--start", type=float, default=0.6)
    p.add_argument("--end", type=float, default=None)
    a = p.parse_args()
    a.work = Path(a.work)
    a.work.mkdir(parents=True, exist_ok=True)
    names = list(STEPS) if a.steps == ["all"] else a.steps
    for n in names:
        print("==", n)
        STEPS[n](a)
