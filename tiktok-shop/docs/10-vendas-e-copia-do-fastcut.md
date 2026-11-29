# 1) Cópia do FastCut na nuvem? 2) Métrica de vendas

## 1) Rodar uma cópia do FastCut aqui (ambiente da sessão em nuvem)
Teste feito em 29/11/2026:
| Item | Resultado |
|---|---|
| Hardware | 4 CPUs, 15 GB RAM, **sem GPU** |
| ffmpeg, Python 3.13, Node 22 | disponíveis |
| PyPI e GitHub | alcançáveis (yt-dlp e faster-whisper instalam) |
| **TikTok, Hugging Face, Apify** | **bloqueados pela rede do ambiente** |

Consequências:
- Sem Hugging Face não baixa o modelo do Whisper; sem TikTok/Apify não coleta nem baixa referência. Liberar hosts exige aprovação sua e o TikTok usa muitos domínios de CDN (a lista de liberação não aceita curinga), então **não é prático**.
- Sem GPU, transcrever vídeo longo é lento.
- O container é efêmero: tudo que não for commitado some.
- **O FastCut tem material sensível** (cortes de clientes, voz clonada, chaves em `.env`). Não deve ser copiado inteiro para a nuvem.

**Recomendação: dividir o trabalho.**
| Onde | O que roda |
|---|---|
| **Seu PC (FastCut, Apify, GPU)** | Coletar, baixar, transcrever, medir gancho, **editar e renderizar o vídeo final** |
| **Nuvem (esta sessão + repositório)** | Scripts, documentação, consolidação de padrões, roteiros e ganchos, ranking de vendas |
| **Ponte** | GitHub: a sessão do PC commita só **fichas e CSVs pequenos** (sem vídeos, sem chaves) em `tiktok-shop/dados/`; a nuvem lê e consolida |

Se mesmo assim você quiser uma cópia do **código** do FastCut aqui: peça à sessão Fastcut uma exportação **só dos scripts e SKILL.md** (sem mídia, modelos, `.env`, tokens), com varredura de segredos antes. Eu não devo ver nem commitar nada que não passe por essa varredura.

## 2) Métrica de vendas (`scripts/vendas.py`)
Engajamento **não** é venda. Para medir venda, o sinal confiável é a **velocidade de vendas do produto** (unidades/dia) e a receita/dia, não os números do vídeo.

| Fonte de dados de venda | Cobre o Brasil? | Custo | Observação |
|---|---|---|---|
| Affiliate Center / Seller Center (marketplace, oportunidades) | Sim | grátis | Fonte mais confiável; exporte/anote o "vendidos" |
| Kalodata / FastMoss (exportação CSV) | Sim, segundo blogs | ~US$ 29–100/mês, teste grátis 7 dias | Mostra vídeos e GMV por produto |
| ScrapeCreators (API, 1 crédito por consulta de produtos da Shop) | Depende da região | ~US$ 47 por 25 mil créditos | Alternativa programática |
| Ator Apify `scrapewise/tiktok-shop-scraper` | Só EUA/Reino Unido | ~US$ 2,90 por 1.000 produtos | Provavelmente não serve para o Brasil |
| Contador "vendidos" nas páginas públicas dos produtos | Sim | grátis, manual | Anote em dias diferentes |

Como funciona:
1. `importar`: guarda um "retrato" diário (produto, preço, vendidos, avaliação, comissão) em `dados/produtos.csv`.
2. `produtos`: com 2+ retratos em dias diferentes calcula **unidades/dia** e receita/dia, e dá uma nota de 0–100 (penaliza avaliação < 4,3 e preço fora de R$ 30–150).
3. `cruzar`: junta o ranking de engajamento dos vídeos com a nota de vendas do produto que ele anuncia: **nota final = 40% engajamento + 60% vendas**. Vídeo sem produto mapeado fica sem nota final. O mapa `video → produto` é manual (`dados/video_produto.csv`).
4. `ganchos`: com a exportação dos SEUS vídeos (views, cliques, pedidos), mostra pedidos por 1.000 views por tipo de gancho. **Essa é a única métrica que valida de verdade** um gancho.

Limites:
- A velocidade exige pelo menos 2 dias de dados; 7 dias é melhor.
- "Vendidos" público pode ser arredondado ("1,2 mil") e mistura todos os vendedores do produto.
- Um produto que vende muito pode estar vendendo por preço, marca ou anúncio, não pelo vídeo.
- Com poucos vídeos por gancho, a diferença pode ser sorte.

Testado só com dados simulados (3 produtos, 3 vídeos). Nenhuma exportação real do Kalodata/FastMoss foi lida, então os nomes das colunas reais podem exigir ajuste nos apelidos (`ALIAS` no script).
