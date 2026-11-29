# Arquitetura: usar o que já existe no seu PC + Apify

## Inventário (resposta da sessão Fastcut, 29/11/2026)
| Peça | Onde | Serve para |
|---|---|---|
| `watch_video.py`, `precise_cut.py` | FastCut | Ver/transcrever vídeo e cortar com precisão |
| `corte.py`, `render_corte.py`, `confere_corte.py`, `pre_checa.py` | `C:\FastCut\cortes_yt` | Pipeline de cortes + revisão automática |
| `referencias_perfis.py`, `radar_instagram.py`, `coletar_tendencias.py` | `C:\MotorConteudo\scripts` | Coleta de referências via **Apify** (hoje só Instagram) |
| `publicar.py` | `C:\MotorConteudo\scripts` | Agendar posts via Buffer |
| yt-dlp | instalado | Baixar por link |
| Apify | configurado | Raspagem; a skill suporta TikTok, mas nenhum script usa |
| agent-browser | **não instalado** | — |
| agent-reach | **não existe** (e não lê TikTok) | — |

## Fluxo proposto
1. **Coletar** (`scripts/coletar_tiktok_apify.py`, via Apify): buscas e hashtags do nicho → ranking por salvos/views, compart./views, comentários e sinal de venda.
2. **Confirmar vendas** nas ferramentas de verdade: Affiliate Center, ou Kalodata/FastMoss (teste grátis de 7 dias). Ranking por engajamento **não prova venda**.
3. **Baixar os top 10–15** (yt-dlp, só para análise local) → `analisar_referencia.py` / `watch_video.py` (transcrição, gancho, cortes).
4. **Consolidar** (`consolidar_modelo.py`) → modelo + esqueleto de roteiro.
5. **Você grava o cru** → edição FastCut (preset vertical de produto) ou `editar.py` → `pre_checa.py`.
6. **Postar** pelo TikTok Studio (manual/agendado). Buffer não é o caminho para TikTok Shop com cesta.

## Sobre raspagem (posição corrigida)
- Coletar dados **públicos** via serviço terceiro (Apify) é prática comum, mas viola os Termos do TikTok; o risco é o serviço quebrar ou ser bloqueado.
- **Regra de ouro:** nunca raspar com a sua conta logada, cookies ou sessão do TikTok. Isso põe sua conta de vendedor em risco.
- **Não** baixar para repostar. Baixar só para análise local, privada.
- Custo (blogs; confira nas páginas): ator `clockworks/tiktok-scraper` ≈ US$ 1,70–3,70 por 1.000 resultados; ScrapeCreators (API) ≈ US$ 47 por 25 mil créditos, 1 crédito por consulta de produtos da Shop (cobertura fora dos EUA depende da região).
- `scrapewise/tiktok-shop-scraper` (vendidos/avaliações) só aparece com cobertura EUA/Reino Unido: **provavelmente não cobre o Brasil**.

## Skills do print (verificadas só em páginas públicas)
| Item | O que é de fato | Uso |
|---|---|---|
| CreatOK (`@creatok/cli`, repo EchoSell/creatok-skills) | Cliente de um serviço **hospedado**: envia a URL do TikTok para análise remota. Requer conta/login. Pacote sem licença declarada. Também gera vídeo com IA | Só a parte de **análise** interessa; ignore `video-generate`/remix com IA |
| "TikTok Video Research (Hooks & Formats)" no Agensi | **Não achei** esse nome exato. Achei skills parecidas: Viral Short-Form Content Research, TikTok Hook & Trend Engine | Verifique no catálogo antes |
| Social Media Data Scraper (MCP Market, ScrapeCreators) | Plausível: ScrapeCreators tem endpoints de TikTok, Shop e transcrição | Alternativa paga ao Apify |
| `bradautomates/head-of-content` `tiktok-research` | Skill open source de pesquisa baseada no Apify TikTok Scraper | Boa referência para adaptar |

## Não testado
`coletar_tiktok_apify.py` foi testado só com dados simulados. Os nomes dos campos de entrada/saída do ator Apify vêm de memória e podem precisar de ajuste na primeira execução real. Nenhum custo foi gerado.
