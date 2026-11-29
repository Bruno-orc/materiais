#!/usr/bin/env python3
"""Analisa um vídeo de REFERÊNCIA (arquivo local) e gera uma ficha de estrutura.

NÃO baixa nada da internet: você salva/grava a tela do vídeo e passa o arquivo.
Mede (com ffmpeg, multiplataforma): duração, cortes de cena, ritmo, silêncio,
volume, quadros do gancho (0-3 s). Se `faster-whisper` estiver instalado
(pip install faster-whisper), transcreve a fala e separa gancho e CTA.

Uso:
  python3 scripts/analisar_referencia.py ref1.mp4 --views 250000 --likes 12000 \
      --comentarios 800 --compartilhamentos 1500 --link URL --produto "organizador"
Saída: saida/refs/<nome>/ficha.json, ficha.md, quadros/gancho_*.jpg
"""
import argparse, json, os, re, shutil, statistics, subprocess, sys


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(arq):
    r = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate",
            "-of", "json", arq])
    d = json.loads(r.stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), {})
    num, den = (v.get("r_frame_rate", "30/1").split("/") + ["1"])[:2]
    return dict(duracao=float(d["format"]["duration"]), largura=v.get("width"), altura=v.get("height"),
                fps=round(float(num) / float(den or 1), 1),
                tem_audio=any(s["codec_type"] == "audio" for s in d["streams"]))


def cortes(arq, limiar):
    r = sh(["ffmpeg", "-hide_banner", "-i", arq, "-vf", f"select='gt(scene,{limiar})',showinfo",
            "-an", "-f", "null", "-"])
    return [round(float(m), 2) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr)]


def silencio(arq):
    r = sh(["ffmpeg", "-hide_banner", "-i", arq, "-af", "silencedetect=noise=-35dB:d=0.6", "-vn", "-f", "null", "-"])
    return round(sum(float(x) for x in re.findall(r"silence_duration: ([0-9.]+)", r.stderr)), 2)


def volume(arq):
    r = sh(["ffmpeg", "-hide_banner", "-i", arq, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"])
    m = re.findall(r"I:\s+(-?[0-9.]+) LUFS", r.stderr)
    return float(m[-1]) if m else None


def quadros(arq, pasta, dur):
    os.makedirs(pasta, exist_ok=True)
    for t in (0.0, 0.5, 1.0, 2.0, 3.0, max(dur - 2, 0)):
        nome = "final" if t == max(dur - 2, 0) and t > 3 else f"gancho_{t:.1f}s"
        sh(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", arq, "-frames:v", "1", "-vf", "scale=540:-2",
            os.path.join(pasta, nome + ".jpg")])


def transcrever(arq):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return None
    m = WhisperModel(os.environ.get("WHISPER_MODEL", "small"), compute_type="int8")
    segs, _ = m.transcribe(arq, language="pt", word_timestamps=True)
    palavras = []
    for s in segs:
        for w in (s.words or []):
            palavras.append((round(w.start, 2), round(w.end, 2), w.word.strip()))
    return palavras


TIPOS = [("pergunta", r"\?"), ("dor", r"cansad|problema|para de|chega de|odeio|nunca mais"),
         ("resultado", r"\bem \d+|segundos|minutos|dias|resolv|acabou"),
         ("prova", r"test(ei|ei|ado)|comprei|review|funciona"),
         ("curiosidade", r"ningu[eé]m|segredo|descobri|o motivo|ver(dade)?"),
         ("numero", r"\d")]


def tipo_gancho(txt):
    t = txt.lower()
    achados = [n for n, rx in TIPOS if re.search(rx, t)]
    return achados or ["indefinido (ver quadros)"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--saida", default="saida/refs")
    ap.add_argument("--limiar", type=float, default=0.30, help="sensibilidade do corte (menor = mais cortes)")
    for k in ("views", "likes", "comentarios", "compartilhamentos", "salvos"):
        ap.add_argument(f"--{k}", type=int)
    ap.add_argument("--link"); ap.add_argument("--produto"); ap.add_argument("--nota", default="")
    a = ap.parse_args()
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        sys.exit("Instale o ffmpeg (inclui ffprobe).")
    nome = os.path.splitext(os.path.basename(a.video))[0]
    pasta = os.path.join(a.saida, nome); os.makedirs(pasta, exist_ok=True)
    info = probe(a.video); dur = info["duracao"]
    cs = cortes(a.video, a.limiar)
    pontos = [0.0] + cs + [dur]
    planos = [round(b - a_, 2) for a_, b in zip(pontos, pontos[1:])]
    ficha = dict(arquivo=a.video, link=a.link, produto=a.produto, nota=a.nota, **info,
                 metricas=dict(views=a.views, likes=a.likes, comentarios=a.comentarios,
                               compartilhamentos=a.compartilhamentos, salvos=a.salvos),
                 cortes_s=cs, n_cortes=len(cs), duracao_media_plano_s=round(statistics.mean(planos), 2),
                 cortes_por_min=round(len(cs) / dur * 60, 1), cortes_nos_3s=sum(c <= 3 for c in cs),
                 primeiro_corte_s=cs[0] if cs else None, silencio_total_s=silencio(a.video) if info["tem_audio"] else None,
                 loudness_lufs=volume(a.video) if info["tem_audio"] else None)
    if a.views:
        ficha["metricas"]["engajamento_pct"] = round(100 * ((a.likes or 0) + (a.comentarios or 0) +
                                                           (a.compartilhamentos or 0)) / a.views, 2)
    palavras = transcrever(a.video) if info["tem_audio"] else None
    if palavras:
        gancho = " ".join(w for s, e, w in palavras if s < 3.2)
        cta = " ".join(w for s, e, w in palavras if s > dur - 6)
        ficha.update(transcricao=" ".join(w for _, _, w in palavras), gancho_falado=gancho, cta_falado=cta,
                     palavras_por_min=round(len(palavras) / dur * 60), tipo_gancho=tipo_gancho(gancho))
    else:
        ficha["transcricao"] = None
        ficha["aviso"] = "Sem transcrição: instale `pip install faster-whisper` ou veja os quadros e escreva o gancho em 'gancho_falado'."
    quadros(a.video, os.path.join(pasta, "quadros"), dur)
    json.dump(ficha, open(os.path.join(pasta, "ficha.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    md = [f"# Ficha: {nome}", f"- Duração: {dur:.1f}s · {info['largura']}x{info['altura']} · {info['fps']} fps",
          f"- Cortes: {len(cs)} ({ficha['cortes_por_min']}/min) · plano médio {ficha['duracao_media_plano_s']}s · cortes nos 3 s: {ficha['cortes_nos_3s']}",
          f"- Primeiro corte: {ficha['primeiro_corte_s']}s", f"- Loudness: {ficha['loudness_lufs']} LUFS · silêncio: {ficha['silencio_total_s']}s",
          f"- Métricas: {ficha['metricas']}", f"- Gancho (fala 0-3 s): {ficha.get('gancho_falado', '(preencher)')}",
          f"- Tipo de gancho: {ficha.get('tipo_gancho', '(preencher)')}", f"- CTA: {ficha.get('cta_falado', '(preencher)')}",
          f"- Cortes em: {cs}", "", "Quadros do gancho em `quadros/` (olhe: texto na tela, movimento, rosto?)."]
    open(os.path.join(pasta, "ficha.md"), "w", encoding="utf-8").write("\n".join(md))
    print("\n".join(md)); print(f"\nSalvo em {pasta}")


if __name__ == "__main__":
    main()
