#!/usr/bin/env python3
"""Pontua produtos candidatos (utilitários) ANTES de comprar/gravar. Gratuito e sem internet.

Entrada: CSV com colunas (0-5 = nota sua, 5 é o melhor):
  produto, categoria, preco, demonstravel, problema_visivel, antes_depois, tamanho, comissao_pct,
  avaliacao, risco (0 nenhum, 1 baixo, 2 médio, 3 alto: sem fio/Anatel, saúde, infantil, alimento, segurança),
  concorrencia (0-5: 5 = poucos vídeos iguais), vel_dia (opcional: unidades/dia do vendas.py)
Uso: python3 scripts/pontuar_produto.py templates/candidatos-exemplo.csv
Os pesos são hipóteses minhas: ajuste conforme seus vídeos mostrarem o que vende."""
import csv, math, sys
PESOS = dict(demonstravel=22, problema_visivel=18, antes_depois=15, tamanho=8, concorrencia=7)   # soma 70
def n(x, d=None):
    try: return float(str(x).replace(",", ".").strip())
    except ValueError: return d
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig"))) if len(sys.argv) > 1 else sys.exit(__doc__)
out = []
for r in rows:
    s, faltou = 0.0, []
    for k, w in PESOS.items():
        v = n(r.get(k))
        if v is None: faltou.append(k); v = 2.5
        s += w * v / 5
    com, av, preco, vel = n(r.get("comissao_pct")), n(r.get("avaliacao")), n(r.get("preco")), n(r.get("vel_dia"))
    s += 10 * min((com or 0) / 15, 1)                                   # comissão/margem (15%+ = nota cheia)
    s += 5 * (min(max((av or 4.0) - 3.5, 0) / 1.3, 1))                  # avaliação 3,5 -> 4,8
    if vel is not None: s += 10 * min(math.log10(1 + max(vel, 0)) / 2.5, 1)   # velocidade de vendas
    else: s += 5                                                         # sem dado: neutro
    if preco is not None and not (20 <= preco <= 150): s *= 0.8
    risco = int(n(r.get("risco"), 0) or 0); s *= (1 - 0.12 * risco)
    out.append((round(s, 1), r["produto"], r.get("categoria", ""), risco, faltou, preco is None))
out.sort(reverse=True)
print(f"{'Nota':>5}  {'Risco':>5}  Produto [categoria]")
for s, p, c, rk, f, sp in out:
    obs = (" · sem nota em: " + ",".join(f)) if f else ""
    obs += " · sem preço" if sp else ""
    print(f"{s:>5}  {rk:>5}  {p} [{c}]{obs}")
print("\nNota 0-100. Risco 3 corta ~36%. Produto com nota alta e risco ≥ 2: confirme no Seller/Affiliate Center se pode ser anunciado antes de gravar.")
