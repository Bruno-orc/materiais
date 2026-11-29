---
name: tiktokshop
description: Fábrica automática de vídeos para TikTok Shop com produto REAL (sem vídeo de IA). Use quando o usuário disser /tiktokshop, "pesquisar tiktok shop", "editar vídeo do produto", "fila de postagem" ou "métricas tiktok shop". Pesquisa vídeos/ganchos do TikTok Shop, edita o vídeo cru do produto com a estrutura aprendida e prepara a postagem.
---

# /tiktokshop

Projeto: pasta `C:\FastCut\tiktok_shop` (use a mesma pasta de trabalho). Scripts de apoio do repositório `materiais/tiktok-shop/scripts` (analisar_referencia.py, consolidar_modelo.py, gerar_ganchos.py, fila_postagem.py, vendas.py, pre_checa.py), se disponíveis; senão use as skills/scripts do FastCut.

## Regras inegociáveis
- Tudo focado em **TikTok Shop** (legenda/hashtags com sinal de Shop, vídeos com produto à vista).
- **Só dados públicos.** Nunca usar login, cookies ou sessão de contas TikTok do usuário (nada de `--cookies-from-browser`). Nunca guardar nem mostrar chaves.
- Baixar vídeo de terceiros **só para análise local**; nunca reutilizar filmagem, fala ou música para postar, **nem em forma de cortes ou recortes** (direitos autorais e política de conteúdo não original). Material de terceiros só com autorização por escrito do dono. Reaproveitar é permitido para os vídeos do PRÓPRIO usuário (várias versões/cortes de uma mesma gravação).
- **Zero vídeo gerado por IA** (nada de veo, kling, heygen, hypit para gerar imagem/vídeo). Só o vídeo cru do usuário.
- Não instalar nada novo, gastar crédito pago nem postar sem o usuário confirmar. Falhou? Pare e diga onde e por quê.
- Antes de usar um script que não conhece, rode `--help` e leia: não adivinhe parâmetros.

## /tiktokshop pesquisar <nicho>
1. Coleta pública (skill `apify-ultimate-scraper`, país BR, sem baixar vídeo no Apify): buscas e hashtags do nicho + TikTok Shop (ex.: "<nicho> tiktok shop", #tiktokshopbrasil, #achadinhos, #tiktokmefezcomprar). Teto de itens e de crédito definido pelo usuário (padrão: 100 itens; referência real: 90 resultados custaram US$ 0,42, crédito gratuito mensal do Apify de US$ 5). Salvar `coleta/bruto.json`.
2. **Filtrar só vídeos com produto TikTok Shop vinculado usando o campo `hasTikTokShopProduct` do próprio bruto do Apify** (não use palavras da legenda: em teste real, "link na bio" e Shopee contaminaram o ranking). Ranquear (`coletar_tiktok_apify.py --arquivo coleta/bruto.json --so-shop` ou a fórmula: salvos/views 30, compart./views 25, coment./views 15, curtidas/views 10, alcance 10, sinal de Shop 10). Esta nota é **engajamento**, não venda.
3. Baixar o top 10 com `ingest_url.py` (yt-dlp com `curl_cffi` já instalado neste PC; **sem cookies**). Se falhar, avise o usuário.
4. Para cada vídeo: `transcribe.py`, `hook_finder.py`, `watch_video.py`. Ficha por vídeo em `fichas/NN.md`: link, métricas, duração, cortes (nº e tempos), frase de abertura (0–3 s falada), tipo de gancho, dor atacada, CTA, o que aparece na tela nos 3 s iniciais (olhe os quadros).
5. Consolidar em `MODELO.md`: medianas de duração e cortes/min, % com corte nos 3 s, contagem por tipo de gancho, 10 frases de abertura, 5 padrões. **n pequeno = hipótese.**
6. Resumo ao usuário (máx. 15 linhas).

## /tiktokshop editar <pasta com os vídeos crus> --produto "<nome>" [--dor "..."] [--problema "..."]
1. Ler `MODELO.md`. Gerar 3 ganchos de TIPOS diferentes (`gerar_ganchos.py` ou escrever) para o produto, no padrão do modelo.
2. Para cada cru: transcrever, achar melhores trechos (`clip_candidates.py`, `speech_regions.py`), cortar sem pausas (`precise_cut.py`), montar na estrutura do modelo (gancho 0–3 s com produto em uso e texto grande, planos de ~3 s, preço/comparação VERDADEIRA, CTA "toque no carrinho laranja"; duração-alvo ~20 s; urgência/escassez só se for real; nunca comparar com marca de luxo), legendas palavra a palavra, 9:16 1080x1920, loudness −14 LUFS, música só da biblioteca comercial (ou nenhuma). Efeitos pontuais (`effects`/Remotion) sem exagero: o produto é a estrela.
3. Gerar **3 versões** do mesmo corpo com ganchos diferentes (A/B). Salvar em `saida/prontos/`.
4. Checar cada uma (`pre_checa.py`: 9:16, ≤ 60 s e loudness bloqueiam; corte nos 3 s e duração 12–35 s são só avisos; e a revisão do fluxo produtor+revisor se o usuário usar). Só entregam vídeos que passaram.
5. Enviar a versão de celular ao usuário (SendUserFile) e rodar `/tiktokshop fila`.

## /tiktokshop fila --produto "<nome>"
`fila_postagem.py`: legenda, hashtags, horários (2/dia em rodízio) e registro em `dados/meus_videos.csv` com o tipo de gancho. O usuário só envia o vídeo no app, **anexa o produto (cesta laranja)** e posta. Não há API para anexar produto sem acesso de parceiro; não tente contornar.

## /tiktokshop metricas
O usuário traz as métricas dos vídeos (export do Seller Center/Affiliate Center ou valores) → preencher `dados/meus_videos.csv` (views, cliques, pedidos) → `vendas.py ganchos --arquivo dados/meus_videos.csv`. Só com ≥ 15 vídeos por produto vale decidir o que escalar.
