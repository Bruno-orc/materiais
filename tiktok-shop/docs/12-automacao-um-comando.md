# Automação com um comando: o que dá, o que não dá (29/11/2026)

## O comando
`/tiktokshop` (skill em `skill/tiktokshop/SKILL.md`, para instalar em `~/.claude/skills/tiktokshop/` no PC onde está o FastCut). Subcomandos: `pesquisar <nicho>`, `editar <pasta> --produto "..."`, `fila`, `metricas`. Roda no PC via a sessão do FastCut, controlável do celular pelo Remote Control.

## Automático × manual (realista)
| Etapa | Automático? | Observação |
|---|---|---|
| Achar vídeos/ganchos do TikTok Shop | **Sim** | Apify (público) + ranking por engajamento e sinal de Shop |
| Baixar, transcrever, medir gancho/cortes | **Sim** | FastCut (yt-dlp, WhisperX). Download do TikTok pode ser bloqueado: tentar `curl_cffi` |
| Gerar o modelo e os ganchos | **Sim** | |
| **Editar o vídeo cru** | **Sim** | FastCut + checagem; 3 versões com ganchos diferentes |
| Confirmar que o produto vende | **Parcial** | Dados de venda do Brasil não têm fonte gratuita automatizável. Engajamento ≠ venda |
| Entregar o vídeo e a legenda | **Sim** | Vai ao seu celular + `fila.md` |
| **Postar** | **Semi** | Ver abaixo |
| **Anexar o produto (cesta)** | **Manual** | Ver abaixo |
| Medir engajamento e vendas | **Semi** | Você traz o export; o resto é automático. Painel: fase seguinte |

## Postagem: o que o TikTok permite (fontes: blogs e docs; Brasil não confirmado)
- **Content Posting API, modo rascunho** (`video.upload`): o vídeo chega ao seu **rascunho** e você termina no app. Exige criar app de desenvolvedor, verificar domínio/URL, passar por revisão com vídeo de demonstração, e, para postar direto e público, **auditoria** (sem ela, só privado e com limites). Prazos não são publicados. **Não confirmei se funciona no Brasil.** Vale só se o volume justificar; começa com semanas de trâmite.
- **Anexar produto por API:** existe endpoint "Post Shoppable Video" no Partner Center, mas exige acesso de parceiro de loja. Para afiliado/criador, **sem acesso programático confirmado**: anexar a cesta é manual (como você já previa).
- **Caminho imediato e grátis:** a fila (`fila_postagem.py`) + você envia pelo app/TikTok Studio e anexa o produto. ~1 min por vídeo.

## Painel (fase seguinte)
- Fonte realista: `dados/meus_videos.csv` (preenchido com export do Seller Center/Affiliate Center) + `vendas.py`.
- API do Partner Center tem "Shop video performance" (GMV, GPM por vídeo, até 60 dias) e "Bestsellers" (top 100 com GMV **embaçado em faixas**), mas exige acesso de parceiro; **disponibilidade no Brasil não confirmada**.
- Quando houver ~15 vídeos postados, monto o painel (artifact) com views, cliques, pedidos e pedidos por mil views por tipo de gancho.

## Status do teste de pesquisa no seu PC (Fastcut)
Coleta e ranking rodaram; o **download dos vídeos do TikTok falhou**; falta transcrever. Decisão pendente: instalar `curl_cffi` (grátis, local, sem cookies) ou gastar crédito do Apify nos 10 links.
