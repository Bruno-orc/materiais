#!/usr/bin/env python3
"""Monta a FILA DE POSTAGEM dos vídeos prontos (gratuito, sem API do TikTok).

Para cada vídeo em saida/prontos/*.mp4 gera: legenda + hashtags, horário sugerido, produto a anexar
e uma linha em dados/meus_videos.csv (já com o TIPO DE GANCHO, para medir depois por gancho).
Você só abre o TikTok, envia o vídeo, anexa o produto (cesta) e cola a legenda.

Uso: python3 scripts/fila_postagem.py --produto "Organizador de gaveta" --hashtags achadinhos tiktokshopbrasil casa \
        --ganchos dor curiosidade prova --por-dia 2 --inicio 2026-12-01
  (--ganchos: um tipo por vídeo, na ordem alfabética dos arquivos; se faltar, repete em rodízio)
Saída: saida/fila.md, saida/fila.csv e dados/meus_videos.csv (acrescenta, sem apagar)."""
import argparse, csv, datetime as dt, glob, os, re
ap = argparse.ArgumentParser()
ap.add_argument("--produto", required=True); ap.add_argument("--hashtags", nargs="*", default=["tiktokshopbrasil", "achadinhos"])
ap.add_argument("--ganchos", nargs="*", default=["dor", "curiosidade", "prova"]); ap.add_argument("--por-dia", type=int, default=2)
ap.add_argument("--inicio", default=(dt.date.today() + dt.timedelta(days=1)).isoformat()); ap.add_argument("--pasta", default="saida/prontos")
ap.add_argument("--legenda", default="")
a = ap.parse_args()
vids = sorted(glob.glob(os.path.join(a.pasta, "*.mp4")))
if not vids: raise SystemExit(f"Nenhum .mp4 em {a.pasta}. Os vídeos editados vão para essa pasta.")
HORAS = ["08:00", "12:30", "19:30", "21:30"]          # janelas de teste (docs/05); troque pelos horários dos seus seguidores
dia, slot, linhas = dt.date.fromisoformat(a.inicio), 0, []
tags = " ".join("#" + t.lstrip("#") for t in a.hashtags)
for i, v in enumerate(vids):
    hora = HORAS[slot % len(HORAS)] if a.por_dia >= 4 else [HORAS[0], HORAS[2], HORAS[1], HORAS[3]][slot % max(a.por_dia, 1)]
    vid = re.sub(r"\W+", "_", os.path.splitext(os.path.basename(v))[0])
    linhas.append(dict(video=vid, arquivo=v, data=dia.isoformat(), hora=hora, produto=a.produto,
                       tipo_gancho=a.ganchos[i % len(a.ganchos)], legenda=f"{a.legenda} {tags}".strip()))
    slot += 1
    if slot % max(a.por_dia, 1) == 0: dia += dt.timedelta(days=1); slot = 0
os.makedirs("saida", exist_ok=True); os.makedirs("dados", exist_ok=True)
with open("saida/fila.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(linhas[0])); w.writeheader(); w.writerows(linhas)
md = ["# Fila de postagem", "", f"Produto a anexar (cesta laranja): **{a.produto}**", ""]
md += [f"{n}. **{l['data']} {l['hora']}** · `{l['video']}` · gancho: {l['tipo_gancho']}\n   Legenda: {l['legenda']}" for n, l in enumerate(linhas, 1)]
open("saida/fila.md", "w", encoding="utf-8").write("\n".join(md))
novo = not os.path.exists("dados/meus_videos.csv"); ja = set()
if not novo: ja = {r["video"] for r in csv.DictReader(open("dados/meus_videos.csv", encoding="utf-8"))}
with open("dados/meus_videos.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    if novo: w.writerow(["video", "tipo_gancho", "produto", "data_postagem", "views", "cliques", "pedidos"])
    for l in linhas:
        if l["video"] not in ja: w.writerow([l["video"], l["tipo_gancho"], l["produto"], l["data"], "", "", ""])
print("\n".join(md)); print("\nRegistro para métricas: dados/meus_videos.csv (preencha views/cliques/pedidos após 48 h)")
