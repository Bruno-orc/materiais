#!/usr/bin/env python3
"""Atalho único do fluxo. Tudo gratuito e local.
  python3 scripts/rodar.py refs                      analisa todos os vídeos em referencias/ e gera o MODELO
  python3 scripts/rodar.py ganchos --produto ... --problema ...
  python3 scripts/rodar.py editar meu-roteiro.json   edita o vídeo cru (plano B ffmpeg; no PC prefira o FastCut)
  python3 scripts/rodar.py checar saida/video.mp4    checagem antes de postar
  python3 scripts/rodar.py vendas <importar|produtos|cruzar|ganchos> ...
"""
import glob, os, subprocess, sys
S = os.path.dirname(os.path.abspath(__file__)); py = sys.executable
run = lambda *c: subprocess.call([py, *c])
cmd, rest = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
if cmd == "refs":
    vids = sorted(glob.glob("referencias/*.mp4") + glob.glob("referencias/*.mov") + glob.glob("referencias/*.webm"))
    if not vids: sys.exit("Coloque os vídeos de referência em referencias/ (ver docs/00-comecar-aqui.md).")
    for v in vids: print("\n>>", v); run(os.path.join(S, "analisar_referencia.py"), v, *rest)
    run(os.path.join(S, "consolidar_modelo.py"))
elif cmd == "ganchos": run(os.path.join(S, "gerar_ganchos.py"), *rest)
elif cmd == "editar": run(os.path.join(S, "editar.py"), *rest)
elif cmd == "checar": sys.exit(run(os.path.join(S, "pre_checa.py"), *rest))
elif cmd == "vendas": run(os.path.join(S, "vendas.py"), *rest)
else: print(__doc__)
