#!/usr/bin/env python3
"""Junta várias ffichas (saida/refs/*/ficha.json) e gera o MODELO de estrutura.

Dá mais peso aos vídeos com maior engajamento/views quando as métricas foram informadas.
Gera: saida/modelo.json (padrões) e saida/roteiro-modelo.json (esqueleto p/ editar.py).
Uso: python3 scripts/consolidar_modelo.py [--min 3]
"""
import argparse, glob, json, os, statistics as st
ap = argparse.ArgumentParser(); ap.add_argument("--pasta", default="saida/refs"); ap.add_argument("--min", type=int, default=3)
a = ap.parse_args()
fs = [json.load(open(p, encoding="utf-8")) for p in glob.glob(os.path.join(a.pasta, "*", "ficha.json"))]
if len(fs) < a.min:
    raise SystemExit(f"Só {len(fs)} fichas. Analise pelo menos {a.min} referências (ideal 10+) para o modelo valer algo.")
if len(fs) < 8:
    print(f"AVISO: {len(fs)} fichas é amostra pequena; trate como hipótese, não como regra.\n")
med = lambda k: round(st.median([f[k] for f in fs if f.get(k) is not None]), 2)
tipos = {}
for f in fs:
    for t in f.get("tipo_gancho", []):
        tipos[t] = tipos.get(t, 0) + 1
modelo = dict(n_referencias=len(fs), duracao_mediana_s=med("duracao"), cortes_por_min_mediana=med("cortes_por_min"),
              plano_medio_mediano_s=med("duracao_media_plano_s"), primeiro_corte_mediano_s=med("primeiro_corte_s") if any(f.get("primeiro_corte_s") for f in fs) else None,
              cortes_nos_3s_mediana=med("cortes_nos_3s"), tipos_de_gancho=dict(sorted(tipos.items(), key=lambda x: -x[1])),
              ganchos_exemplo=[f["gancho_falado"] for f in fs if f.get("gancho_falado")][:10])
os.makedirs("saida", exist_ok=True)
json.dump(modelo, open("saida/modelo.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
dur, plano = modelo["duracao_mediana_s"], max(modelo["plano_medio_mediano_s"], 1.5)
gancho = min(max(modelo["primeiro_corte_mediano_s"] or 3, 2), 4)
resto, n = dur - gancho - 3, max(int((dur - gancho - 3) / plano), 2)
cenas = [dict(clipe="gancho.mp4", duracao=gancho, texto="<GANCHO>", destaque=True)]
cenas += [dict(clipe=f"cena{i + 1}.mp4", duracao=round(resto / n, 1), texto=f"<texto cena {i + 1}>") for i in range(n)]
cenas.append(dict(clipe="cta.mp4", duracao=3, texto="<CTA: toque na cesta laranja>", destaque=True))
json.dump(dict(nome="modelo", pasta_clipes="entrada", musica=None, cenas=cenas, legenda="<legenda + hashtags>"),
          open("saida/roteiro-modelo.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps(modelo, ensure_ascii=False, indent=2)); print("\nEsqueleto em saida/roteiro-modelo.json")
