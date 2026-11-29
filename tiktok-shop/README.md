# TikTok Shop — Fábrica de vídeos com produto real (sem IA generativa)

Você grava o produto com a câmera. O resto (corte, enquadramento 9:16, texto de gancho,
música, áudio, legenda de postagem) sai de um roteiro + `scripts/editar.py`.

## Fluxo semanal (≈ 3 h para 10–14 vídeos)

| Etapa | O que fazer | Onde |
|---|---|---|
| 1. Pesquisar | Achar 5–10 vídeos vencedores do seu nicho e anotar o gancho | `docs/02-pesquisa.md` |
| 2. Roteirizar | Escolher gancho + fórmula, preencher o roteiro | `docs/03-ganchos-e-formulas.md`, `templates/` |
| 3. Gravar | Seguir a lista de planos (shot list) | `docs/04-gravacao.md` |
| 4. Editar | `python3 scripts/editar.py meu-roteiro.json` | `scripts/editar.py` |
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
