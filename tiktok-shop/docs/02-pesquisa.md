# Pesquisa de vídeos vencedores → modelo de estrutura

Objetivo: ter uma amostra de vídeos que realmente vendem no seu nicho e extrair **o padrão** (gancho, ritmo, duração, CTA).

## Passo a passo (1x por nicho, ~2 h; depois 30 min/semana)
1. **Escolher o nicho/produto-candidato** (ver README).
2. **Coletar 10 a 20 referências** do nicho:
   - Busca no TikTok: "[produto] achadinho", ordene por mais recentes/mais curtidos; salve na coleção "Referências".
   - Creator Center / Creative Center (Top Ads, Brasil, 30 dias, categoria, ordenado por CTR).
   - Opcional pago: Kalodata/FastMoss para ver quais **vídeos geram vendas**, não só views.
   - Critério: views ≥ 10× a média do perfil, comentários perguntando "onde compra", vendas visíveis.
3. **Salvar cada vídeo como arquivo** (gravação de tela do celular serve) em `referencias/`. Esta ferramenta NÃO baixa nada por você: evita violar Termos do TikTok e dá controle ao usuário.
4. **Analisar cada um:**
   `python3 scripts/analisar_referencia.py referencias/ref01.mp4 --views 250000 --likes 12000 --comentarios 800 --compartilhamentos 1500 --link URL --produto "organizador"`
   Gera `saida/refs/ref01/ficha.md` com duração, cortes, ritmo, loudness, quadros do gancho (0–3 s) e, se `faster-whisper` estiver instalado, gancho falado, tipo de gancho e CTA.
5. **Olhar os quadros do gancho** e completar à mão: texto na tela, tem rosto/mão?, tem movimento?
6. **Consolidar:** `python3 scripts/consolidar_modelo.py` → `saida/modelo.json` (medianas de duração, cortes/min, tipos de gancho) e `saida/roteiro-modelo.json` (esqueleto de roteiro).
7. **Regravar com SEU produto** seguindo o esqueleto. Nunca reutilize filmagem, fala palavra por palavra ou música de terceiros.

## Regras de leitura dos dados
- Menos de 8 referências = hipótese, não padrão.
- Ganchos de **anúncio** (Creative Center) não são ganchos **orgânicos**. Teste os dois.
- Um padrão só é "validado" quando SEUS vídeos feitos com ele superarem sua média (ver `docs/08-validacao.md`).
