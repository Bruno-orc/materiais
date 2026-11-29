# O que está validado e o que não está

## Testado aqui (29/11/2026, em vídeos sintéticos, não em vídeos reais de TikTok)
| Peça | Resultado |
|---|---|
| `editar.py` | Gera 1080x1920, AAC, loudness -14 LUFS, texto sobreposto |
| `analisar_referencia.py` | Detectou corretamente os cortes (4 em 12,5 s, a cada 2,5 s), duração, loudness, quadros |
| `consolidar_modelo.py` | Gera medianas e esqueleto de roteiro; avisa se há poucas fichas |
| `pre_checa.py` | Detecta formato, duração, loudness e falta de corte nos 3 s (falhou onde devia) |
| `projecao.py` | Usa a tabela de taxas de jul/2026 |

## NÃO testado
- Transcrição (`faster-whisper` não estava instalado aqui) e a classificação de tipo de gancho (regex simples, só uma pista).
- Emojis no texto do vídeo (a fonte padrão não os desenha).
- Qualquer ferramenta de terceiros da lista (só li as páginas).
- O fluxo no seu Windows e com o FastCut.
- **Nenhum padrão de gancho foi validado contra vendas reais.** Isso só acontece com seus vídeos publicados.

## Como validar de verdade (teste A/B simples)
1. Mesmo produto, mesmo corpo de vídeo, **3 ganchos diferentes** (um de cada tipo do modelo).
2. Poste em dias/horários próximos, sem impulsionar.
3. Após 48 h compare: retenção em 3 s, tempo médio assistido, cliques no produto, pedidos.
4. Vencedor vira o padrão; repita com 3 novos ganchos. Meta mínima: 15 vídeos por produto.

Referências de retenção que circulam (**de blogs, sem fonte oficial**): 3 s de retenção 70–85% bom, <50% fraco; conclusão média ~18–24%. Use só como régua inicial; vale o seu Analytics.
