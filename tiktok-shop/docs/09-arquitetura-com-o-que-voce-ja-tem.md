# Arquitetura com o que você já tem no PC (atualizado 29/11/2026)

Fonte: inventário completo feito pela sessão "Fastcut" no seu PC (somente leitura, nada instalado/alterado).

## Inventário real
**Skills globais (`~/.claude/skills`)**
| Skill | O que faz | Papel no TikTok Shop |
|---|---|---|
| **`fastcut`** (a que você lembrava) | Transcreve (WhisperX), ranqueia ganchos (`hook_finder.py`), sugere cortes (`clip_candidates.py`), baixa por link com yt-dlp (`ingest_url.py`), detecta cenas (`watch_video.py`) | **Análise de referências + edição** |
| `effects` | 45 efeitos para vídeo de pessoa falando | Acabamento visual |
| Remotion (várias) | Vídeo por código | Texto de gancho, selos, destaques |
| `humanizer`, `humanizer-ptbr` | Naturaliza texto | Legendas e roteiros |
| `agent-browser` | Só a skill; **programa não instalado** | Não usar por enquanto |
| `hypit` | Produção de vídeo com Hypit | Não verifiquei; evitar se for IA |

**Projeto `C:\MotorConteudo` (`.claude\skills`)**: `apify-ultimate-scraper` (**raspa TikTok, Instagram e YouTube via Apify, já configurado**), `radar`, `pesquisa`, `escreve`, `checagem`, `revisao-material` e outras. Scripts: `referencias_perfis.py`, `radar_instagram.py`, `coletar_tendencias.py` (Apify, hoje só Instagram), `publicar.py` (Buffer).

**Scripts do FastCut**: `transcribe.py`, `transcribe_batch.py` (CPU; GPU em `C:\FastCut\_gpu`), `speech_regions.py`, `precise_cut.py`, e o pipeline `C:\FastCut\cortes_yt` (`corte.py`, `render_corte.py`, `confere_corte.py`, `pre_checa.py`).

**Não existem:** `agent-reach`, pasta AutoSocialMedia, `.claude\skills` dentro de `C:\FastCut`.

## Avaliação do fluxo do print (coleta → padrões → adaptação)
| Etapa do print | Veredito | Ajuste |
|---|---|---|
| 1. Coletar e filtrar "por engajamento ou vendas" | Parcial | Raspagem dá **engajamento**, não vendas. Venda se confirma no Affiliate Center ou Kalodata/FastMoss. Usar `apify-ultimate-scraper` (já configurado) |
| 2. Ler transcrições dos 10 melhores e listar frases de abertura, dores e elementos visuais | **Funciona, e é aqui que o `fastcut` brilha** | O print diz que skills gratuitas falham em capturar o áudio. Você tem WhisperX local. Baixar com `ingest_url.py` (só análise), `transcribe.py` + `hook_finder.py` + `watch_video.py`. Elementos visuais: olhar os quadros |
| 3. Adaptar com "Viral TikTok Content Agent Skill" | Não necessário | Não verifiquei essa skill. Escrevo os ganchos adaptados ao produto (+ `humanizer-ptbr`). Cuidado: skills desse tipo costumam gerar vídeo com IA |

## Fluxo final
1. **Coletar** (Apify) 3 buscas × ~30 resultados → ranking por salvos/views, compart./views, comentários, sinal de venda.
2. **Confirmar vendas** (Affiliate Center ou Kalodata/FastMoss) nos 10 melhores.
3. **Baixar os 10** (`ingest_url.py`, só análise local).
4. **Analisar** (`transcribe.py`, `hook_finder.py`, `watch_video.py`) → ficha por vídeo.
5. **Consolidar** o modelo (medianas de duração, cortes/min, tipos de gancho, 10 frases de abertura).
6. **Você grava o cru** do produto.
7. **Editar** (`fastcut` + `effects`/Remotion; plano B `scripts/editar.py`) e **checar** (`scripts/pre_checa.py`, formato TikTok).
8. **Postar** pelo TikTok Studio.

## Regras
- Só dados públicos, sem login nem cookies da sua conta TikTok.
- Baixar só para análise local, nunca para repostar.
- Replicar a **estrutura e o tipo de gancho**, não a filmagem nem a fala palavra por palavra.
- Custo Apify (blogs, confira): ~US$ 1,70–3,70 por 1.000 resultados.

## Não testado
`scripts/coletar_tiktok_apify.py` só com dados simulados. Skills e scripts do seu PC: só li a descrição; **não os executei**.
