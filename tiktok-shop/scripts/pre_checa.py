#!/usr/bin/env python3
"""Checagem final antes de postar. Uso: python3 scripts/pre_checa.py saida/video.mp4 [--max 60]"""
import argparse, json, re, subprocess, sys
ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--max", type=float, default=60)
a = ap.parse_args()
p = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration,size",
                               "-of", "json", a.video], capture_output=True, text=True).stdout)
v = next(s for s in p["streams"] if s["codec_type"] == "video"); dur = float(p["format"]["duration"])
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.video, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
lufs = re.findall(r"I:\s+(-?[0-9.]+) LUFS", r); lufs = float(lufs[-1]) if lufs else None
c = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.video, "-vf", "select='gt(scene,0.3)',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
cortes3 = sum(float(x) <= 3 for x in re.findall(r"pts_time:([0-9.]+)", c))
checks = [("9:16 (1080x1920)", (v["width"], v["height"]) == (1080, 1920), f'{v["width"]}x{v["height"]}'),
          (f"duração ≤ {a.max:.0f}s", dur <= a.max, f"{dur:.1f}s"),
          ("tem áudio", any(s["codec_type"] == "audio" for s in p["streams"]), ""),
          ("loudness -16 a -12 LUFS", lufs is not None and -16 <= lufs <= -12, str(lufs)),
          ("AVISO movimento nos 3 s (≥1 corte; 6 de 10 refs do Shop têm)", cortes3 >= 1, f"{cortes3} cortes"),
          ("AVISO duração 12–35 s (mediana das refs: 20 s)", 12 <= dur <= 35, f"{dur:.1f}s"),
          ("tamanho < 500 MB", int(p["format"]["size"]) < 500e6, f'{int(p["format"]["size"]) / 1e6:.0f} MB')]
bad = 0
for n, ok, d in checks:
    aviso = n.startswith("AVISO")          # avisos não bloqueiam: orientam
    print(("OK    " if ok else ("AVISO " if aviso else "FALHA ")), n.replace("AVISO ", ""), d); bad += (not ok) and not aviso
print("\nManual: gancho com texto? CTA claro? sem marca d'água? produto anexado? música comercial?")
sys.exit(1 if bad else 0)
