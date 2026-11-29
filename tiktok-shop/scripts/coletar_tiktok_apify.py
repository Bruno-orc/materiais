#!/usr/bin/env python3
"""Coleta vídeos PÚBLICOS do TikTok via Apify (ator clockworks/tiktok-scraper) e ranqueia
os que têm sinais de venda/gancho forte. Roda no SEU PC (precisa do token Apify).

REGRAS DE SEGURANÇA: só dados públicos, sem login e sem cookies da sua conta TikTok.

Uso:
  set APIFY_TOKEN=...            (Windows)  |  export APIFY_TOKEN=...  (Mac/Linux)
  python3 scripts/coletar_tiktok_apify.py --busca "organizador de gaveta" "achadinhos casa" \
        --hashtags tiktokshopbrasil achadinhos --por-busca 30 --top 15
  python3 scripts/coletar_tiktok_apify.py --arquivo saida/coleta/bruto.json   # reprocessa sem gastar crédito
Saída: saida/coleta/bruto.json, ranking.csv, ranking.md (link, métricas, nota)
Custo estimado: ~US$ 1,70 a 3,70 por 1.000 resultados (confira na página do ator).
"""
import argparse, csv, json, os, re, sys, urllib.request

ATOR = os.environ.get("APIFY_ATOR", "clockworks~tiktok-scraper")
SINAIS_VENDA = re.compile(r"tiktok ?shop|cesta|carrinho|link (na|no)|achadinho|comprei|cupom|frete gr[aá]tis|#ad\b|publi", re.I)
INTENCAO = re.compile(r"onde (compr|acho)|link|quanto (custa|é)|pre[cç]o|quero|comprei|funciona", re.I)


def chamar_apify(buscas, hashtags, por_busca):
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Defina APIFY_TOKEN (Apify → Settings → Integrations). Ou use --arquivo para reprocessar.")
    entrada = {"resultsPerPage": por_busca, "shouldDownloadVideos": False, "shouldDownloadCovers": False,
               "proxyCountryCode": "BR"}
    if buscas: entrada["searchQueries"] = buscas
    if hashtags: entrada["hashtags"] = hashtags
    url = f"https://api.apify.com/v2/acts/{ATOR}/run-sync-get-dataset-items?token={token}"
    req = urllib.request.Request(url, json.dumps(entrada).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=900) as r:
        return json.load(r)


def num(v):
    return v if isinstance(v, (int, float)) else 0


def eh_shop(v, usar_campo):
    """Com o campo oficial `hasTikTokShopProduct` (ator clockworks) usa-o; sem ele, cai na busca por palavras."""
    if usar_campo:
        return bool(v.get("hasTikTokShopProduct"))
    texto = " ".join([str(v.get("text", ""))] + [h.get("name", "") if isinstance(h, dict) else str(h) for h in v.get("hashtags", [])])
    return bool(SINAIS_VENDA.search(texto))


def nota(v, usar_campo=False):
    """Nota 0-100 usando proporções (evita premiar só quem tem muita audiência)."""
    views = max(num(v.get("playCount")), 1)
    salvos, comp, coment, curt = (num(v.get("collectCount")), num(v.get("shareCount")),
                                  num(v.get("commentCount")), num(v.get("diggCount")))
    taxa_salvo, taxa_comp = salvos / views, comp / views            # sinal de intenção/utilidade
    taxa_coment, taxa_curt = coment / views, curt / views
    venda = eh_shop(v, usar_campo)
    pts = (min(taxa_salvo / 0.02, 1) * 30 + min(taxa_comp / 0.01, 1) * 25 + min(taxa_coment / 0.005, 1) * 15
           + min(taxa_curt / 0.10, 1) * 10 + min(views / 500_000, 1) * 10 + (10 if venda else 0))
    return round(pts, 1), venda


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--busca", nargs="*", default=[]); ap.add_argument("--hashtags", nargs="*", default=[])
    ap.add_argument("--por-busca", type=int, default=30); ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--min-views", type=int, default=20000); ap.add_argument("--so-shop", action="store_true", help="só vídeos com sinal de TikTok Shop na legenda/hashtags"); ap.add_argument("--arquivo")
    ap.add_argument("--saida", default="saida/coleta")
    a = ap.parse_args()
    os.makedirs(a.saida, exist_ok=True)
    if a.arquivo:
        dados = json.load(open(a.arquivo, encoding="utf-8"))
    else:
        if not (a.busca or a.hashtags): sys.exit("Informe --busca e/ou --hashtags.")
        dados = chamar_apify(a.busca, a.hashtags, a.por_busca)
        json.dump(dados, open(os.path.join(a.saida, "bruto.json"), "w", encoding="utf-8"), ensure_ascii=False)
    usar_campo = any("hasTikTokShopProduct" in v for v in dados)
    print("Filtro TikTok Shop:", "campo oficial hasTikTokShopProduct" if usar_campo else "palavras na legenda (menos confiável)")
    linhas, vistos = [], set()
    for v in dados:
        url = v.get("webVideoUrl") or v.get("url")
        if not url or url in vistos or num(v.get("playCount")) < a.min_views:
            continue
        vistos.add(url)
        n, venda = nota(v, usar_campo)
        if a.so_shop and not venda:
            continue
        linhas.append(dict(nota=n, sinal_venda=venda, views=num(v.get("playCount")), curtidas=num(v.get("diggCount")),
                           salvos=num(v.get("collectCount")), compart=num(v.get("shareCount")),
                           coment=num(v.get("commentCount")),
                           dur_s=(v.get("videoMeta") or {}).get("duration"),
                           autor=(v.get("authorMeta") or {}).get("name"), link=url,
                           texto=str(v.get("text", ""))[:140].replace("\n", " ")))
    linhas.sort(key=lambda x: -x["nota"])
    if not linhas: sys.exit("Nada passou do filtro de views. Baixe --min-views ou amplie as buscas.")
    with open(os.path.join(a.saida, "ranking.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0])); w.writeheader(); w.writerows(linhas)
    md = ["# Ranking de referências (use como PONTO DE PARTIDA, confirme no vídeo)", "",
          "| # | Nota | Venda? | Views | Salvos | Compart. | Dur | Autor | Link |", "|---|---|---|---|---|---|---|---|---|"]
    for i, l in enumerate(linhas[:a.top], 1):
        md.append(f"| {i} | {l['nota']} | {'sim' if l['sinal_venda'] else '-'} | {l['views']:,} | {l['salvos']:,} | "
                  f"{l['compart']:,} | {l['dur_s']} | {l['autor']} | {l['link']} |")
    md += ["", "Nota = salvos/views (30) + compart./views (25) + coment./views (15) + curtidas/views (10) + alcance (10) + produto TikTok Shop vinculado (10).",
           "Limite: 'Shop' = vídeo com produto vinculado (campo oficial, ou palavras se o campo não existir). NÃO prova vendas. Confirme no Affiliate Center/Kalodata."]
    open(os.path.join(a.saida, "ranking.md"), "w", encoding="utf-8").write("\n".join(md))
    print("\n".join(md[:4 + a.top])); print(f"\n{len(linhas)} vídeos pontuados. Arquivos em {a.saida}/")


if __name__ == "__main__":
    main()
