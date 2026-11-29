# Fluxo completo e GRATUITO (guia mestre)

Custo de ferramentas: **R$ 0**. Cada etapa diz onde roda: 📱 celular · 💻 PC (FastCut) · ☁️ esta sessão/repositório.
Única possível despesa: crédito do Apify. Se a sua conta estiver no plano gratuito, ele costuma incluir crédito mensal (**confirme no painel**); 100 resultados custariam cerca de US$ 0,4 pelas tabelas dos blogs. Sem crédito, use o caminho manual.

## Fase 0 — Setup único (30 min)
- 📱 Conta TikTok + cadastro no TikTok Shop/Seller Center e/ou Affiliate Center (grátis). Requisitos de afiliado (um blog cita 1.000 seguidores e 18+): **confirme no app**.
- 💻 ffmpeg, Python 3.9+, FastCut já instalado. Pasta `referencias/` para vídeos de referência.

## Fase 1 — Escolher PRODUTO (venda real, grátis)
Fontes gratuitas, da mais para a menos confiável:
1. 📱 **Affiliate Center → Marketplace** e a página do produto no app (mostra "vendidos", avaliação, comissão). Fonte oficial.
2. 📱 **Radar Sendyx** (`sendyx.com/radar`): segundo a busca, ranking gratuito de faturamento/unidades em 30 dias por categoria e faixa de preço. **Não consegui abrir daqui; não verifiquei.** Confira se é grátis e o que mostra.
3. 📱 **Mercado Livre "Mais vendidos"** e Shopee: produto que vende muito lá e aparece em vídeos virais é boa pista.
4. 📱 **Creative Center** (Top Ads, Brasil, 30 dias): mostra anúncios, não vendas. Algumas abas podem exigir login.
5. Seus próprios dados (Fase 5): a mais valiosa.

Como registrar sem ferramenta paga: tire **prints** das listas (Marketplace/Radar) em dias diferentes e **envie aqui**. Eu leio as imagens e monto o CSV (`templates/produtos-exemplo.csv`). Depois:
`python3 scripts/rodar.py vendas importar --arquivo produtos.csv --data AAAA-MM-DD` (repita em outro dia) e `python3 scripts/rodar.py vendas produtos`.
Critérios: preço R$ 30–150, avaliação ≥ 4,3, demonstrável em 5 s, velocidade de vendas crescendo, comissão/margem ≥ 40%.

## Fase 2 — Achar VÍDEOS que vendem esse produto (grátis)
- 📱 Busca do TikTok pelo produto, ordenar por mais curtidos/recentes; salvar na coleção "Referências".
- 💻 **Automático (opcional):** pedir ao FastCut a coleta pelo Apify (3 buscas × 30 resultados) e ranking por engajamento (`coletar_tiktok_apify.py`). Sem crédito Apify: faça manual.
- Junte 10–20 vídeos com o produto à vista. O ranking mede **engajamento**; a venda vem da Fase 1 via `vendas cruzar`.

## Fase 3 — Analisar GANCHO e estrutura (grátis, local)
- 💻 Baixar só para análise (yt-dlp do FastCut, sem cookies da sua conta) em `referencias/`.
- 💻 FastCut: `transcribe.py`, `hook_finder.py`, `watch_video.py` (transcrição, gancho, cenas). Alternativa: `python3 scripts/rodar.py refs` (medidas por ffmpeg; transcrição se `pip install faster-whisper`).
- ☁️/💻 `consolidar_modelo.py` gera `saida/modelo.json` (duração, cortes/min, tipos de gancho) e um esqueleto de roteiro.
- Olhe os quadros do gancho (texto na tela, movimento, mão/rosto).

## Fase 4 — Roteiro, gravação e edição
- ☁️ `python3 scripts/rodar.py ganchos --produto ... --dor ... --problema ...` gera variações de gancho (1 de cada tipo para o A/B). Posso refiná-las aqui.
- 📱 Gravar o cru: `docs/04-gravacao.md` (planos: gancho, problema, demo, detalhe, CTA; 2 takes).
- 💻 Editar: FastCut (+ `effects`/Remotion) ou plano B `python3 scripts/rodar.py editar roteiro.json`.
- 💻 Checar: `python3 scripts/rodar.py checar saida/video.mp4` (9:16, ≤ 60 s, loudness, corte nos 3 s).
- Regra: replicar **estrutura e tipo de gancho**, nunca filmagem ou fala alheia.

## Fase 5 — Postar e fechar o ciclo (o que realmente valida)
- 📱 Postar pelo TikTok Studio (grátis, agendável), com o produto anexado (cesta laranja). Veja `docs/05-postagem.md`.
- 📱 Após 48 h, anote por vídeo: tipo de gancho, views, cliques no produto, pedidos (`templates/meus_videos.csv`).
- ☁️ `python3 scripts/rodar.py vendas ganchos --arquivo meus_videos.csv`: pedidos por mil views por tipo de gancho. Só isso confirma um padrão. Mínimo 15 vídeos por produto.

## Semana tipo
Seg: produto + referências · Ter: análise + ganchos · Qua: gravar 10 vídeos · Qui–Dom: editar e postar 1–2/dia · Dom: anotar métricas e decidir (escalar, trocar gancho ou matar).

## O que está testado
Ver `docs/08-validacao.md` e `docs/11-fontes-gratuitas.md`. Tudo foi testado só com dados e vídeos simulados.
