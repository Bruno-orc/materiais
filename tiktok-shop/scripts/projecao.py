#!/usr/bin/env python3
"""Projeção de ganhos TikTok Shop. Todos os números são HIPÓTESES: troque pelos seus.
Uso: python3 scripts/projecao.py --preco 79.90 --custo 28 --comissao 0.06 --videos-dia 2
"""
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("--preco", type=float, default=79.90)
ap.add_argument("--custo", type=float, default=28.0, help="custo do produto + embalagem")
ap.add_argument("--comissao", type=float, default=None, help="% da plataforma; se omitido, usa a tabela de jul/2026 (CONFIRME no Seller Center)")
ap.add_argument("--taxa-fixa", type=float, default=None, help="R$ fixos por item; se omitido, usa a tabela")
ap.add_argument("--afiliado", type=float, default=0.0, help="comissão de afiliado sobre o preço (0.10 = 10%%); só nas vendas via criador")
ap.add_argument("--frete-subsidio", type=float, default=6.0, help="parte do frete que você paga")
ap.add_argument("--videos-dia", type=int, default=2)
ap.add_argument("--dias", type=int, default=30)
ap.add_argument("--ads", type=float, default=0.0, help="gasto mensal com anúncios")
a = ap.parse_args()

# Tabela segundo blogs (jul/2026): <R$50 -> 10% + R$4 ; >=R$50 -> 6% + R$6. NÃO verificado no Seller Center.
com = a.comissao if a.comissao is not None else (0.10 if a.preco < 50 else 0.06)
fixa = a.taxa_fixa if a.taxa_fixa is not None else (4.0 if a.preco < 50 else 6.0)
lucro_un = a.preco * (1 - com - a.afiliado) - fixa - a.custo - a.frete_subsidio
print(f"Taxa: {com:.0%} + R$ {fixa:.2f} fixos por item; afiliado {a.afiliado:.0%}")
print(f"Lucro por unidade: R$ {lucro_un:.2f}  (margem {lucro_un / a.preco:.0%})\n")
# views médias por vídeo, CTR do vídeo p/ produto, conversão da página
cenarios = {
    "Conservador": dict(views=800, ctr=0.008, conv=0.02),
    "Realista":    dict(views=4000, ctr=0.012, conv=0.03),
    "Otimista":    dict(views=20000, ctr=0.015, conv=0.04),
}
n = a.videos_dia * a.dias
print(f"{n} vídeos em {a.dias} dias\n")
print(f"{'Cenário':<13}{'Views':>10}{'Pedidos':>9}{'Faturam.':>12}{'Lucro':>11}")
for nome, c in cenarios.items():
    views = n * c["views"]
    ped = views * c["ctr"] * c["conv"]
    fat = ped * a.preco
    luc = ped * lucro_un - a.ads
    print(f"{nome:<13}{views:>10,.0f}{ped:>9.0f}{fat:>12,.2f}{luc:>11,.2f}")
print("\nAviso: nos 1-2 primeiros meses o normal é ficar no Conservador. Veja docs/06.")
