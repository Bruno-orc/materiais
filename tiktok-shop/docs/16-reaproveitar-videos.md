# Reaproveitar vídeos: o que pode e o que não pode

## Não pode (e por que atrapalha o seu objetivo)
- **Cortar/regravar vídeos de outros criadores** que você achou no TikTok: é uso de conteúdo alheio sem autorização (direitos autorais) e cai na política de **conteúdo não original** do TikTok (menos alcance, remoção, perda de comissão).
- Em TikTok Shop há um problema extra: o produto que aparece no vídeo do outro **não é o seu**. Anexar o seu link num vídeo que mostra outro produto é **enganoso** e gera devolução e punição.
- Por isso o `/tiktokshop` só **estuda** esses vídeos (estrutura, ritmo, gancho) e nunca os usa na edição. Isso já é o "modelo" que construímos.

## Pode (e economiza gravação)
| Estratégia | Como | Esforço |
|---|---|---|
| **1 gravação → 6–10 vídeos** | Grave os planos do `docs/15` uma vez; eu monto vídeos diferentes mudando **gancho, ordem dos planos, texto e duração** (15 s, 20 s, 30 s) | ~15 min de gravação por produto |
| **Seus próprios vídeos antigos** | Qualquer vídeo seu (inclusive longos, lives, reviews) vira cortes com o `fastcut` (`clip_candidates.py`) | Só enviar |
| **Planos de contexto (B-roll) de bancos gratuitos** | Pexels/Pixabay etc. têm licença para uso comercial (**confira a licença de cada clipe**); serve só para cenas de contexto ("sofá sujo", "reunião com áudio ruim"), **nunca** para mostrar o produto | Baixo |
| **Material oficial da marca/vendedor** | Peça autorização **por escrito** (mensagem/e-mail) para usar as imagens/vídeos da Hollyland/EMEET/VAP no seu vídeo. Muitas lojas oferecem materiais a afiliados; **não verifiquei** se essas oferecem | Médio |
| **Vídeos de outro criador com autorização** | Combine e guarde a autorização por escrito (ou pague um criador/UGC). O TikTok tem mecanismos de autorização para impulsionar post de outro criador; **não verifiquei** os detalhes para o Brasil | Médio |
| **Recursos nativos (Stitch/Duet)** | O TikTok permite reagir a vídeos de quem habilitou; **não verifiquei** se aceita anexar produto Shop | Baixo |

Observação: ao usar vídeo de terceiros com autorização, o produto mostrado tem que ser **o mesmo** que você anexa.

## O que o `/tiktokshop` faz com seus vídeos já existentes
`/tiktokshop editar <pasta> --produto "..."`: transcreve, acha os melhores trechos, corta pausas, monta na estrutura do modelo, legenda, 9:16, 3 versões. **Só com material seu ou autorizado.**
