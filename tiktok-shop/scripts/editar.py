#!/usr/bin/env python3
"""Editor automático de vídeos TikTok Shop (100% ffmpeg, sem IA generativa).

Uso:
    python3 scripts/editar.py templates/roteiro-exemplo.json
    python3 scripts/editar.py meu-roteiro.json --saida saida/produto.mp4

O roteiro (JSON) lista as cenas: qual clipe gravado por você, qual trecho,
qual texto aparece na tela. O script corta, enquadra em 9:16 (1080x1920),
escreve o texto (gancho em destaque), junta, mixa música baixinha
(opcional) e normaliza o áudio. Saída pronta para postar.
"""
import argparse, json, os, shutil, subprocess, sys, tempfile

W, H, FPS = 1080, 1920, 30
FONT = next((f for f in [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf"] if os.path.exists(f)), None)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit("ffmpeg falhou:\n" + r.stderr[-1500:])


def esc(t):
    return (t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’")
             .replace("%", "\\%").replace("\n", " "))


def wrap(t, n=20):
    out, line = [], ""
    for w in t.split():
        if len(line) + len(w) + 1 > n and line:
            out.append(line); line = w
        else:
            line = (line + " " + w).strip()
    return out + [line]


def cena(i, c, base, tmp, tem_audio_original):
    arq = os.path.join(base, c["clipe"])
    ini, dur = float(c.get("inicio", 0)), float(c["duracao"])
    vf = [f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1"]
    if c.get("zoom"):  # zoom lento (efeito "punch-in") para dar ritmo
        vf.append(f"zoompan=z='min(zoom+0.0008,1.12)':d=1:s={W}x{H}:fps={FPS}")
    texto = c.get("texto")
    if texto and FONT:
        tam = 84 if c.get("destaque") else 64
        y0 = 260 if c.get("destaque") else 1250
        for k, ln in enumerate(wrap(texto)):
            vf.append(
                f"drawtext=fontfile='{FONT}':text='{esc(ln)}':fontsize={tam}:fontcolor=white"
                f":borderw=7:bordercolor=black:x=(w-text_w)/2:y={y0 + k * (tam + 14)}")
    vel = float(c.get("velocidade", 1.0))
    if vel != 1.0:
        vf.insert(0, f"setpts=PTS/{vel}")
    out = os.path.join(tmp, f"c{i:02d}.mp4")
    af = f"atempo={vel}," if vel != 1.0 else ""
    af += "aresample=48000"
    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", str(ini), "-t", str(dur * vel), "-i", arq]
    if not tem_audio_original:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest"]
    cmd += ["-vf", ",".join(vf), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "20",
            "-pix_fmt", "yuv420p"]
    cmd += ["-af", af] if tem_audio_original else []
    cmd += ["-c:a", "aac", "-ar", "48000", "-ac", "2", out]
    run(cmd)
    return out


def tem_audio(arq):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                        "stream=index", "-of", "csv=p=0", arq], capture_output=True, text=True)
    return bool(r.stdout.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("roteiro")
    ap.add_argument("--saida")
    a = ap.parse_args()
    if not shutil.which("ffmpeg"):
        sys.exit("Instale o ffmpeg primeiro (ver docs/00-comecar-aqui.md).")
    rot = json.load(open(a.roteiro, encoding="utf-8"))
    base = os.path.abspath(rot.get("pasta_clipes", "entrada"))
    saida = a.saida or os.path.join("saida", rot.get("nome", "video") + ".mp4")
    os.makedirs(os.path.dirname(saida) or ".", exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        partes = [cena(i, c, base, tmp, tem_audio(os.path.join(base, c["clipe"])))
                  for i, c in enumerate(rot["cenas"])]
        lista = os.path.join(tmp, "lista.txt")
        open(lista, "w").write("".join(f"file '{p}'\n" for p in partes))
        bruto = os.path.join(tmp, "bruto.mp4")
        run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lista,
             "-c", "copy", bruto])
        musica = rot.get("musica")
        if musica:  # música baixa, com 'ducking' automático sob a sua voz
            run(["ffmpeg", "-y", "-v", "error", "-i", bruto, "-stream_loop", "-1", "-i", musica,
                 "-filter_complex",
                 "[1:a]volume=0.25[m];[m][0:a]sidechaincompress=threshold=0.03:ratio=8[d];"
                 "[0:a][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]",
                 "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-shortest", saida])
        else:
            run(["ffmpeg", "-y", "-v", "error", "-i", bruto, "-af", "loudnorm=I=-14:TP=-1.5",
                 "-c:v", "copy", "-c:a", "aac", saida])
    print("Pronto:", saida)
    if rot.get("legenda"):
        print("\nLEGENDA PARA POSTAR:\n" + rot["legenda"])


if __name__ == "__main__":
    main()
