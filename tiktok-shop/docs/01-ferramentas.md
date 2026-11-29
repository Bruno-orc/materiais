# Ferramentas e skills pesquisadas (29/11/2026)

**Como foi buscado:** (1) catálogo de skills da conta: nada de TikTok ativo; (2) CLI `npx skills find` (o "Find Skills"): 0 resultados para tiktok, remotion, ffmpeg, whisper e hooks; (3) catálogo de plugins: achados **Social Media Skills** e **AI Skills** (ver abaixo); (4) busca na web/GitHub. Revisão de README/SKILL.md feita por leitura das páginas: **nada foi instalado nem executado, e o código dos scripts só foi lido em parte**.

## Plugins do catálogo da sua conta (precisam ser ativados por você)
| Plugin | Skills úteis | Observação |
|---|---|---|
| **Social Media Skills** (comunidade, 106 skills) | `tiktok-script`, `hook-writer`, `viral-reverse-engineering`, `short-form-video-script`, `capcut`, `captions-and-clipping`, `tiktok-video-publishing`, `experimentation-and-ab-testing`, `hashtag-strategy` | Não li o conteúdo (só aparece depois de ativado). **Evitar** `veo-3`, `heygen`, `kling`, `runway`, `synthesia`, `ai-video` (vídeo de IA). |
| **AI Skills** | `find-skills`, `research-methods`, `planning` | Contém a skill find-skills. |

## Skills/repositórios para ANALISAR vídeos vencedores
| Ferramenta | O que entrega | Plataforma | Veredito |
|---|---|---|---|
| [jakalwaz/reelscope](https://github.com/jakalwaz/reelscope) | Transcrição, gancho, mapa de cenas, cortes/min, energia da voz, modelo para refazer | **Só Mac Apple Silicon** | Melhor desenho, mas não roda no Windows. 1 estrela, 10 commits |
| [kakiubica/analyze-social](https://github.com/kakiubica/analyze-social) | Baixa o post, extrai quadros e transcreve | Só Mac | Pode ler cookies do Chrome (desligável com `SOCIAL_COOKIES=none`) |
| [Lettiiii/tiktok-analyzer](https://github.com/Lettiiii/tiktok-analyzer) | metadados + transcrição + quadros (faster-whisper) | Provavelmente multiplataforma (não testado) | Script curto e legível (~60 linhas), MIT. **Não** mede gancho nem ritmo sozinho |
| [sofianetirecht/hook-maker](https://github.com/sofianetirecht/hook-maker) | Pontua e reescreve ganchos, roteiro com tempos | Texto: qualquer SO; vídeo: só Mac | Instalação manda registrar um servidor MCP local; revisar antes. Repo novo (5 commits) |
| novitckii.com `/analyze` | Mapa segundo a segundo + 3 ângulos de reescrita | — | **Não consegui abrir o site** (bloqueado na rede desta sessão) |

**Conclusão:** nenhuma faz tudo e a maioria é só para Mac. Por isso a **análise foi construída aqui** (`scripts/analisar_referencia.py`), multiplataforma, usando ffmpeg + faster-whisper opcional.

## Skills/repositórios para EDITAR
| Ferramenta | Uso | Veredito |
|---|---|---|
| **FastCut do seu PC** (`C:\FastCut`: Remotion 4, Kit Elementos/Remocn, presets, Whisper large-v3, `pre_checa.py`, fluxo produtor+revisor) | Edição principal | **Melhor opção**: já é seu e já rodou em dezenas de vídeos. Falta só criar o preset 9:16 de produto |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) (oficial, 8,3 mil estrelas) | `/remotion-captions`, `/remotion-markup`, `/remotion-render` etc. Instalação: `npx skills add remotion-dev/skills` | Baixo risco. Não verifiquei licença nem se as legendas estilo TikTok (palavra a palavra) estão cobertas. Remotion tem licença própria para uso comercial: **confira** |
| [EverythingAI-Pro/ai-video-editor](https://github.com/EverythingAI-Pro/ai-video-editor) (MIT) | Corte de pausas, legenda palavra a palavra, cor, Shorts | Mac/Linux (Windows só via WSL). Manda áudio ao ElevenLabs se houver chave |
| `scripts/editar.py` (este repositório) | Plano B só com ffmpeg: corte, 9:16, texto, música, loudness | Testado |

## Dados de produto/mercado
| Fonte | Para quê | Custo (blogs; **confirme no site**) |
|---|---|---|
| TikTok Creative Center (Top Ads) | Ganchos e anúncios com melhor CTR, filtre Brasil + 30 dias + seu nicho | Grátis. É sinal de **anúncio**, não de venda orgânica |
| Seller Center / Affiliate Center | Oportunidades e comissões | Grátis |
| Kalodata, FastMoss, PiPiAds | Vendas estimadas por produto/vídeo | ~US$ 29 a 100/mês; teste de 7 dias (cuidado com renovação automática) |

## Não usar
`davidteather/TikTokBot`, `gitbixxs/TikTok-Shop` (clonam vídeo alheio, voz IA), `drawrowfly/tiktok-scraper` (scraping viola Termos do TikTok).
