# Modelo TikTok Shop: casa e organização (n = 10, 29/11/2026)

Base: 10 vídeos com produto do TikTok Shop vinculado (`hasTikTokShopProduct`) do ranking de 24, vindos de 3 buscas BR. Análise e fichas feitas pela sessão Fastcut (arquivos em `C:\FastCut\tiktok_shop\`, não lidos por mim; usei o texto que ela escreveu). **Nota do ranking = engajamento, não venda. n pequeno = tendência, não regra.** Dados resumidos em `dados/referencias_shop_casa.json`.

## Números
| Medida | Valor |
|---|---|
| Duração mediana | **20 s** |
| Cortes por minuto (mediana) | **~16** (plano médio ~2,9 s) |
| Corte nos 3 primeiros segundos | **6 de 10** |
| Abertura com produto em uso, sem rosto | **8 de 10** |
| Dor presente no gancho | **6 de 10** (tipo principal "dor": 4) |
| Fala "carrinho laranja" | **6 de 10** (+2 dizem "link") |
| Fecha com urgência ("antes que acabe") | **5 de 10** |

## Padrões
1. **Produto em uso no primeiro quadro**, sem "oi, gente" nem apresentação.
2. **A dor doméstica (ou o resultado) na primeira frase**, concreta e pequena: pano podre, sapato úmido, água na torneira, geladeira bagunçada.
3. **CTA falado: "carrinho laranja"** (+ urgência). Quase ninguém usa #tiktokshop; a venda acontece na fala.
4. **Curto e direto:** dor → produto resolvendo → preço/benefício → CTA.
5. **Preço baixo como argumento com âncora** ("menos de 13 reais", "parece de rica mas é baratinho").

## Fórmula-base (para testar)
`0–3 s` produto em uso + dor/resultado (texto na tela repete a ideia) → `3–15 s` demonstração em planos de ~3 s → `final` preço/comparação + "toque no carrinho laranja". Template: `templates/roteiro-shop.json` (~20 s, testado).

## O que NÃO copiar / cuidados
- **Escassez só se for verdadeira.** "Antes que acabe" sem estoque limitado real viola `docs/07` (falsa escassez) e as regras da plataforma. Use cupom/estoque real.
- **Marca de luxo na comparação** ("estilo Zara Home") pode enganar e gerar problema; compare com a **categoria**, não com a marca.
- Não copie fala nem filmagem: use a **estrutura** (ver `docs/02`).
- Transcrição automática erra (ficha 05: "Deus que me free de pano pôde"). Para vídeo seu, use modelo maior e revise.

## Ajustes feitos no pipeline por causa destes dados
- `pre_checa.py`: "corte nos 3 s" virou **aviso** (só 6/10 têm); duração 12–35 s é aviso.
- `ganchos.json`: novos tipos (identificação, preço) e variações no padrão observado.
- `roteiro-shop.json`: estrutura de ~20 s com 7 cenas.

## Produtos que apareceram (todos baratos, demonstráveis em segundos)
bandeja secante de pia, travessas, organizadores de geladeira, prateleiras deslizantes de pia, rodo/esfregão, centrífuga de salada, secador de sapato, gabinete de pia de coluna, kit de copos, rodo mágico (< R$ 13). Cada um é um **candidato**, não prova de venda.
