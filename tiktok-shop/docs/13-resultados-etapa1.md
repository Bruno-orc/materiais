# Resultados reais da Etapa 1 (rodada no PC pela sessão Fastcut, 29/11/2026)

Fonte: relato da sessão Fastcut (os arquivos estão em `C:\FastCut\tiktok_shop` e **não foram lidos por mim**; só o que ela escreveu na conversa).

## Números
| Item | Resultado |
|---|---|
| Coleta (Apify, BR, sem baixar vídeo) | 90 vídeos únicos por **US$ 0,42** (crédito grátis do mês: US$ 5) |
| Ranking 1 (por palavras na legenda) | 75 vídeos com ≥ 20 mil views, mas **misturava "link na bio" e Shopee** → descartado como base |
| **Filtro oficial `hasTikTokShopProduct`** | **31 de 90** têm produto do TikTok Shop vinculado; **24** passam de 20 mil views |
| Download | falhou (yt-dlp sem personificação de navegador); **resolvido instalando `curl_cffi`**, sem cookies |
| Top 10 do TikTok Shop | baixando/transcrevendo (15–25 min) quando este documento foi escrito |

## Aprendizados
1. **Só 1/3 dos vídeos de "achadinho" é TikTok Shop de verdade.** O filtro por palavras erra; o campo oficial acerta. A skill e o coletor foram atualizados.
2. No ranking misturado, os mais salvos eram **listas longas (58–76 s)** de "link na bio". Não são o formato do TikTok Shop; **não tomar como modelo**.
3. O único curto do top 5 (23 s, "PARE DE GASTAR GÁS! Ferver água no fogão é coisa do passado!") abre com **dor direta + promessa de economia**. É só um exemplo; n é pequeno.
4. Custo de pesquisa é baixo: ~US$ 0,005 por vídeo. Dá para repetir toda semana dentro do crédito grátis.

## Pendente
Fichas dos 10 vídeos do TikTok Shop, `MODELO.md` (medianas, tipos de gancho, 10 frases de abertura). Depois disso, comparar com o modelo e gerar os primeiros ganchos para o produto.
