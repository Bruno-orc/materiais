# TikTok Shop — Fábrica de vídeos com produto real (sem IA generativa)

Você grava o produto com a câmera. O resto (corte, enquadramento 9:16, texto de gancho,
música, áudio, legenda de postagem) sai de um roteiro + `scripts/editar.py`.

## Fluxo semanal (≈ 3 h para 10–14 vídeos)

| Etapa | O que fazer | Onde |
|---|---|---|
| 1. Pesquisar | Coletar 10–20 vídeos vencedores, analisar e gerar o modelo | `docs/02-pesquisa.md`, `scripts/analisar_referencia.py`, `scripts/consolidar_modelo.py` |
| 2. Roteirizar | Escolher gancho + fórmula, preencher o roteiro | `docs/03-ganchos-e-formulas.md`, `templates/` |
| 3. Gravar | Seguir a lista de planos (shot list) | `docs/04-gravacao.md` |
| 4. Editar | `python3 scripts/editar.py meu-roteiro.json` | `scripts/editar.py` |
| 4b. Checar | `python3 scripts/pre_checa.py saida/video.mp4` | `scripts/pre_checa.py` |
| 5. Postar | Checklist de legenda, horário, cesta de produto | `docs/05-postagem.md` |
| 6. Medir | Planilha de métricas, matar/escalar | `docs/06-metricas-e-receita.md` |

## Arquivos
- `docs/00-comecar-aqui.md` — setup em 15 min e plano de 30 dias
- `docs/01-ferramentas.md` — repositórios/ferramentas pesquisadas, com veredito
- `docs/07-regras-e-riscos.md` — o que NÃO fazer (conta banida, direitos autorais)
- `templates/ganchos.json` — banco de ganchos
- `scripts/projecao.py` — calculadora de ganhos (hipóteses editáveis)

## Teste rápido
Coloque seus clipes em `entrada/`, copie `templates/roteiro-exemplo.json`, ajuste nomes/textos e rode o editor.
Saída em `saida/`.

- `docs/09-arquitetura-com-o-que-voce-ja-tem.md` — integração com FastCut/Motor/Apify e posição sobre raspagem
- `scripts/coletar_tiktok_apify.py` — coleta e ranking via Apify
- `docs/15-gravacao-dos-seus-produtos.md` — como gravar microfone, bastão de luz, câmera e limpadora; como enviar os crus
- `docs/17-portfolio-de-utilitarios.md` — o que buscar, como pontuar e como montar o portfólio
- `scripts/pontuar_produto.py` — pontuação de produtos candidatos
- `docs/16-reaproveitar-videos.md` — o que pode e o que não pode reaproveitar
- `docs/14-modelo-shop-casa-e-organizacao.md` — modelo real de 10 vídeos do Shop e ajustes
- `templates/roteiro-shop.json` — roteiro de ~20 s no padrão do Shop
- `docs/13-resultados-etapa1.md` — resultados reais da primeira pesquisa (Apify + FastCut)
- `docs/12-automacao-um-comando.md` — comando único `/tiktokshop`, o que é automático e postagem
- `skill/tiktokshop/SKILL.md` — skill para o PC; `scripts/fila_postagem.py` — fila de postagem
- `docs/10-vendas-e-copia-do-fastcut.md` — cópia do FastCut na nuvem x PC e métrica de vendas
- `scripts/vendas.py` — ranking de produtos por velocidade de vendas, cruzamento com vídeos e conversão por gancho
- `docs/08-validacao.md` — o que foi testado, o que não, e como validar com A/B
- `scripts/analisar_referencia.py`, `scripts/consolidar_modelo.py`, `scripts/pre_checa.py`

> Estado: estrutura testada só com vídeos sintéticos. Nenhum padrão de gancho está validado ainda; veja `docs/08-validacao.md`.
