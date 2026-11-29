#!/usr/bin/env python3
"""Gera variações de gancho para o SEU produto a partir de templates/ganchos.json (gratuito, sem IA).
Uso: python3 scripts/gerar_ganchos.py --produto "organizador de gaveta" --dor "gaveta bagunçada" --problema "vive com a gaveta bagunçada" \
       --resultado "gaveta organizada" --tempo "5 minutos" --valor 39 --n 3 --coisa-comum "caixas caras" --erro "dobrar tudo"
Só entram os ganchos cujos campos você preencheu. Saída: saida/ganchos.md (para o teste A/B de 3 ganchos)."""
import argparse, json, os, re
ap = argparse.ArgumentParser()
for k in ("produto", "problema", "problema_verbo", "dor", "resultado", "tempo", "valor", "n", "coisa-comum", "erro", "data", "user"):
    ap.add_argument(f"--{k.replace('_', '-')}", dest=k)
a = {k: v for k, v in vars(ap.parse_args()).items() if v}
base = json.load(open(os.path.join(os.path.dirname(__file__), "..", "templates", "ganchos.json"), encoding="utf-8"))
out, vistos = [], set()
for tipo, lista in base.items():
    for t in lista:
        campos = re.findall(r"\{(\w+)\}", t)
        if all(c in a for c in campos):
            f = t.format(**a)
            if f not in vistos: vistos.add(f); out.append((tipo, f))
if not out: raise SystemExit("Nenhum gancho montado: preencha --produto, --dor (substantivo) e --problema (verbo) pelo menos.")
os.makedirs("saida", exist_ok=True)
md = ["# Ganchos para teste A/B (escolha 1 de cada TIPO, não 3 do mesmo)", ""] + [f"- **{t}**: {f}" for t, f in out]
open("saida/ganchos.md", "w", encoding="utf-8").write("\n".join(md)); print("\n".join(md))
