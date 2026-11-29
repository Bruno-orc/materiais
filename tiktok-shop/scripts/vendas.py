#!/usr/bin/env python3
"""Métrica de VENDAS para escolher produtos, vídeos e ganchos.

Fontes aceitas (qualquer uma, até misturadas): exportação CSV do Kalodata/FastMoss, do
Affiliate Center/Seller Center, ou JSON/CSV do Apify/ScrapeCreators. As colunas são
reconhecidas por apelidos (produto/nome/title, vendidos/sold, preco/price...).

Comandos:
  importar  --arquivo X.csv [--data AAAA-MM-DD]   adiciona um "retrato" do dia em dados/produtos.csv
  produtos  [--min-av 4.3 --preco 30 150 --top 15] ranking por VELOCIDADE de vendas (precisa de >=2 retratos
                                                   em dias diferentes, ou da coluna vendas_periodo)
  cruzar    --videos saida/coleta/ranking.csv --mapa dados/video_produto.csv
                                                   nota final do vídeo = 40% engajamento + 60% vendas do produto
  ganchos   --arquivo meus_videos.csv             conversão REAL dos seus vídeos por tipo de gancho
"""
import argparse, csv, datetime as dt, json, math, os, sys
from collections import defaultdict

LEDGER = "dados/produtos.csv"
CAMPOS = ["data", "id", "nome", "preco", "vendidos_total", "vendas_periodo", "periodo_dias", "avaliacao", "comissao", "loja", "link"]
ALIAS = {"id": ["id", "product_id", "id_produto", "produto_id"],
         "nome": ["nome", "produto", "title", "product_name", "titulo", "name"],
         "preco": ["preco", "preço", "price", "valor", "avg_price"],
         "vendidos_total": ["vendidos_total", "vendidos", "sold", "sold_count", "total_sales", "units_sold_total"],
         "vendas_periodo": ["vendas_periodo", "vendas", "sales", "units_sold", "sales_7d", "periodo", "unidades_30d", "vendas_30d", "unidades vendidas 30d", "sold_30d", "units_30d", "unidades_7d", "vendas_7d", "unidades vendidas 7d", "units_7d"],
         "avaliacao": ["avaliacao", "avaliação", "rating", "product_rating"],
         "comissao": ["comissao", "comissão", "commission", "commission_rate"],
         "loja": ["loja", "shop", "seller", "shop_name"], "link": ["link", "url", "product_url"]}


def numero(x):
    if x is None: return None
    s = str(x).strip().lower().replace("r$", "").replace("$", "").replace("%", "").replace(" ", "")
    if not s: return None
    mult = 1
    for suf, m in (("mil", 1e3), ("k", 1e3), ("mi", 1e6), ("m", 1e6)):
        if s.endswith(suf): s, mult = s[:-len(suf)], m; break
    if "," in s and "." in s: s = s.replace(".", "").replace(",", ".")
    elif "," in s: s = s.replace(",", ".")
    try: return float(s) * mult
    except ValueError: return None


def ler_linhas(arq):
    if arq.endswith(".json"):
        d = json.load(open(arq, encoding="utf-8"));  return d if isinstance(d, list) else d.get("items", [])
    with open(arq, encoding="utf-8-sig") as f:
        amostra = f.read(2048); f.seek(0)
        return list(csv.DictReader(f, delimiter=";" if amostra.count(";") > amostra.count(",") else ","))


def pegar(l, chave, com_nome=False):
    baixo = {str(k).strip().lower(): v for k, v in l.items()}
    for a in ALIAS[chave]:
        if a in baixo and baixo[a] not in (None, ""): return (baixo[a], a) if com_nome else baixo[a]
    return (None, None) if com_nome else None


def carregar():
    return list(csv.DictReader(open(LEDGER, encoding="utf-8"))) if os.path.exists(LEDGER) else []


def importar(a):
    data = a.data or dt.date.today().isoformat(); novas = []
    for l in ler_linhas(a.arquivo):
        r = {c: pegar(l, c) for c in ALIAS}
        _, alias_per = pegar(l, "vendas_periodo", True)
        r["periodo_dias"] = numero(l.get("periodo_dias")) or (30 if alias_per and "30" in alias_per else 7)   # janela da coluna de vendas
        if not r["nome"] and not r["id"]: continue
        r["id"] = r["id"] or r["link"] or r["nome"]; r["data"] = data
        for c in ("preco", "vendidos_total", "vendas_periodo", "avaliacao", "comissao"): r[c] = numero(r[c])
        novas.append(r)
    antigas = [x for x in carregar() if not (x["data"] == data and x["id"] in {n["id"] for n in novas})]
    os.makedirs("dados", exist_ok=True)
    with open(LEDGER, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS); w.writeheader()
        for r in antigas + novas: w.writerow({c: r.get(c) for c in CAMPOS})
    print(f"{len(novas)} produtos gravados com data {data}. Total no registro: {len(antigas) + len(novas)} linhas.")


def velocidades():
    por = defaultdict(list)
    for r in carregar(): por[r["id"]].append(r)
    out = []
    for pid, rs in por.items():
        rs.sort(key=lambda r: r["data"]); u = rs[-1]
        f = lambda k, r=u: numero(r.get(k))
        vel, fonte = None, ""
        tot = [(dt.date.fromisoformat(r["data"]), numero(r["vendidos_total"])) for r in rs if numero(r["vendidos_total"]) is not None]
        if len(tot) >= 2 and (tot[-1][0] - tot[0][0]).days >= 1:
            vel, fonte = (tot[-1][1] - tot[0][1]) / (tot[-1][0] - tot[0][0]).days, f"delta em {(tot[-1][0] - tot[0][0]).days}d"
        elif f("vendas_periodo") is not None:
            dias = f("periodo_dias") or 7
            vel, fonte = f("vendas_periodo") / dias, f"vendas do período/{dias:.0f}d" + ("" if f("periodo_dias") else " (janela assumida: CONFIRME)")
        out.append(dict(id=pid, nome=u["nome"], preco=f("preco"), av=f("avaliacao"), comissao=f("comissao"), vel=vel, fonte=fonte,
                        vendidos=f("vendidos_total"), link=u["link"], n=len(rs)))
    return out


def nota_vendas(p, pmin, pmax, avmin):
    if p["vel"] is None: return None
    rec = (p["vel"] * (p["preco"] or 0))
    s = min(math.log10(1 + max(p["vel"], 0)) / 3, 1) * 70 + min(math.log10(1 + max(rec, 0)) / 5, 1) * 30   # 1000 un/dia -> teto
    if p["av"] is not None and p["av"] < avmin: s *= 0.6
    if p["preco"] and not (pmin <= p["preco"] <= pmax): s *= 0.7
    return round(s, 1)


def produtos(a):
    ps = velocidades()
    if not ps: sys.exit("Registro vazio. Rode `importar` primeiro.")
    for p in ps: p["nota"] = nota_vendas(p, a.preco[0], a.preco[1], a.min_av)
    com, sem = [p for p in ps if p["nota"] is not None], [p for p in ps if p["nota"] is None]
    com.sort(key=lambda p: -p["nota"])
    print(f"{'Nota':>5} {'Vel/dia':>8} {'Preço':>7} {'Aval':>5} {'Com%':>5}  Produto  [fonte]")
    for p in com[:a.top]:
        print(f"{p['nota']:>5} {p['vel']:>8.1f} {p['preco'] or 0:>7.2f} {p['av'] or 0:>5.1f} {p['comissao'] or 0:>5.1f}  {str(p['nome'])[:42]}  [{p['fonte']}]")
    if sem: print(f"\n{len(sem)} produtos sem velocidade: importe outro retrato em OUTRO dia ou use fonte com 'vendas_periodo'.")
    print("\nVelocidade = unidades/dia. Nota premia velocidade e receita/dia; penaliza avaliação baixa e preço fora da faixa.")


def cruzar(a):
    nota = {}
    for p in velocidades():                      # aceita id, link ou nome do produto no mapa
        n = nota_vendas(p, 30, 150, 4.3)
        for chave in (p["id"], p["link"], p["nome"]):
            if chave: nota[chave] = n
    mapa = {r["link"]: r["produto_id"] for r in csv.DictReader(open(a.mapa, encoding="utf-8"))}
    out = []
    for v in csv.DictReader(open(a.videos, encoding="utf-8")):
        pid = mapa.get(v["link"]); nv = nota.get(pid) if pid else None
        eng = numero(v["nota"]); final = round(0.4 * eng + 0.6 * nv, 1) if nv is not None else None
        out.append((final, eng, nv, v["link"], pid))
    out.sort(key=lambda x: (x[0] is None, -(x[0] or 0)))
    print(f"{'Final':>6} {'Engaj':>6} {'Vendas':>7}  Link / produto")
    for f, e, n, l, p in out: print(f"{f if f is not None else '  --':>6} {e:>6} {n if n is not None else '--':>7}  {l}  {p or '(sem produto mapeado: engajamento apenas)'}")


def ganchos(a):
    g = defaultdict(lambda: dict(v=0, cl=0, ped=0, n=0))
    for r in ler_linhas(a.arquivo):
        k = (r.get("tipo_gancho") or "?").strip().lower(); x = g[k]
        x["n"] += 1; x["v"] += numero(r.get("views")) or 0; x["cl"] += numero(r.get("cliques")) or 0; x["ped"] += numero(r.get("pedidos")) or 0
    print(f"{'Gancho':<18}{'Vídeos':>7}{'Views':>10}{'Pedidos':>8}{'Ped/1000 views':>16}")
    for k, x in sorted(g.items(), key=lambda kv: -(kv[1]["ped"] / max(kv[1]["v"], 1))):
        print(f"{k:<18}{x['n']:>7}{x['v']:>10.0f}{x['ped']:>8.0f}{1000 * x['ped'] / max(x['v'], 1):>16.2f}")
    print("\nCom poucos vídeos por gancho (<5) a diferença pode ser sorte. Só vale como padrão com amostra maior.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("importar"); s.add_argument("--arquivo", required=True); s.add_argument("--data"); s.set_defaults(f=importar)
    s = sp.add_parser("produtos"); s.add_argument("--min-av", type=float, default=4.3); s.add_argument("--preco", type=float, nargs=2, default=[30, 150]); s.add_argument("--top", type=int, default=15); s.set_defaults(f=produtos)
    s = sp.add_parser("cruzar"); s.add_argument("--videos", required=True); s.add_argument("--mapa", required=True); s.set_defaults(f=cruzar)
    s = sp.add_parser("ganchos"); s.add_argument("--arquivo", required=True); s.set_defaults(f=ganchos)
    a = ap.parse_args(); a.f(a)
