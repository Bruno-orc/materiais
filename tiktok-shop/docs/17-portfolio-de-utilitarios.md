# Portfólio de utilitários: o que buscar e como ter vídeos únicos

Nicho: **itens úteis do dia a dia** (cozinha, casa, limpeza, carro, ferramentas, tecnologia de criador). Bom formato para TikTok Shop porque quase todo utilitário **se demonstra em segundos**. Mas dados de categoria são fracos: não há ranking oficial de produtos, e os blogs só mostram moda, beleza e casa/decoração como as mais compradas; **automotivo e ferramentas sem dado confiável**. Por isso: teste pequeno, medido.

## 1) O que buscar (checklist de 7 perguntas)
| # | Pergunta | Quer ouvir |
|---|---|---|
| 1 | Dá para mostrar funcionando em **3–5 s**? | Sim |
| 2 | O problema é **visível** (sujeira, bagunça, escuro, ruído)? | Sim |
| 3 | Tem **antes/depois** ou comparação lado a lado? | Sim |
| 4 | Cabe numa mão e é leve (frete barato)? | Sim |
| 5 | Preço entre **R$ 20 e R$ 150** e comissão/margem ≥ 10–15%? | Sim |
| 6 | Avaliação ≥ 4,3 e poucas reclamações de defeito? | Sim |
| 7 | **Risco regulatório** baixo? Sem fio/telecom (Anatel), saúde, infantil, alimento, segurança | Sim |

Pontue com `python3 scripts/pontuar_produto.py templates/candidatos-exemplo.csv`. **As notas de exemplo são chutes meus; troque pelas suas** e pelos dados de venda reais quando tiver. Item sem comissão/avaliação/preço preenchidos perde pontos, então a lista só é comparável depois de preenchida.

## 2) Seus itens hoje (honesto)
| Item | Prós | Cuidados |
|---|---|---|
| **Limpadora de estofados VAP** | Antes/depois forte, problema visível | Teste em canto escondido; não prometa "tira tudo" |
| **Hollyland Lark M1** (assumido) | Prova por áudio A/B | **Sem fio = Anatel.** Para anunciar no Shop o vendedor precisa de homologação; confira se o produto **já existe** no Marketplace. O problema é "ouvido", não visto: vídeo mais difícil |
| **EMEET Pixy 4K** | Rastreamento (se a caixa disser) é visual | Não consegui verificar as especificações; tecnologia cai em categoria regulada |
| **Bastão de luz LED** | Antes/depois imediato | Confirme se tem Bluetooth/app (regulado) |
Tecnologia de criador é **nicho próprio** (público: quem filma), diferente de casa/cozinha. **Ainda não pesquisei o padrão dele.**

## 3) Ideias de categorias para pesquisar (NÃO validadas)
- **Cozinha:** rodo/escova de pia, centrífuga/fatiador, organizadores, tampas ajustáveis.
- **Limpeza:** limpa-estofado, removedor de pelos, escova elétrica, desentupidor.
- **Casa/organização:** organizadores de gaveta/geladeira/pia, ganchos, fita e veda-rosca.
- **Carro:** aspirador portátil, organizador de porta-malas, limpa-vidros, suporte de celular. Evite itens de **segurança** (pneu, freio, assento) e promessas de economia de combustível.
- **Dia a dia:** lanterna recarregável, organizador de cabos, kit de chaves de precisão.
Critério de entrada: passar no checklist e aparecer no Marketplace com comissão.

## 4) Como montar o portfólio sem gastar à toa
1. **Pesquisa antes de comprar:** rodar `/tiktokshop pesquisar "<categoria>"` por categoria (~US$ 0,4 de crédito Apify cada) e ver quais produtos aparecem **com Shop vinculado e engajamento alto**.
2. **Conferir no Affiliate Center:** o produto está no Marketplace? comissão? tem **amostra grátis**?
3. **Pedir amostra** (grátis) em vez de comprar: Marketplace → produto → "Solicitar Amostra". Compromisso: **postar em até 14 dias**, vídeo público ≥ 3 dias. Frete pago pelo vendedor. **Requisito de seguidores varia por fonte (1.000, 2.000 ou 5.000): confirme no app.**
4. **Se não for elegível ainda:** comprar 1 unidade de itens de R$ 15–60 (teste barato). Meta: **5 produtos × 10 vídeos** antes de escalar.
5. **Registrar tudo** em `dados/meus_videos.csv` e comparar por produto e por gancho (`vendas.py ganchos`).

## 5) Como fazer vídeos ÚNICOS (e não repetidos)
- **Sua demonstração real**: seu cenário, sua mão, seu resultado. O TikTok rebaixa conteúdo repetido/copiado.
- **Um teste concreto por vídeo**: "removi essa mancha de café", "gravei a mesma frase com e sem o microfone". Números reais (tempo, custo, antes/depois).
- **Ganchos de tipos diferentes** sobre o mesmo corpo (dor, resultado, curiosidade, preço, prova).
- **Mude a ordem dos planos e a duração** (15/20/30 s) entre versões.
- **Um item por vídeo.** Evite "lista de achadinhos" longa (formato que vimos ser "link na bio", não Shop).
- **Não copie fala nem filmagem** de ninguém (ver `docs/16`).

## 6) Estoque e regras
Se for o vendedor: itens de telefonia/eletrônicos exigem **EAN, número e certificado da Anatel, titularidade de empresa brasileira** (política oficial citada em blogs; confira no Seller Center). Se for afiliado: só anexe o que o Marketplace oferece.
