# Métricas e perspectiva de ganhos

## Rode a calculadora
`python3 scripts/projecao.py --preco 79.90 --custo 28 --comissao 0.06 --videos-dia 2`

## Taxas (blogs, jul/2026; confirme no Seller Center)
Desde 15/07/2026: produto < R$ 50 paga **10% + R$ 4** por item; ≥ R$ 50 paga **6% + R$ 6**. Frete grátis opcional: +6% (máx. R$ 50). Afiliado: comissão definida por você (5–30%), paga só nas vendas via criador. Sem comissão em cancelamento/reembolso no prazo pós-venda. Antes de 15/07 era 6% + R$ 4; o promo de 0% para novos vendedores aparece em um só blog, **não confirmado**.

## Hipóteses (estimativas minhas, NÃO dados garantidos)
| Cenário | Views/vídeo | Vídeo→produto | Conversão |
|---|---|---|---|
| Conservador | 800 | 0,8% | 2% |
| Realista | 4.000 | 1,2% | 3% |
| Otimista | 20.000 | 1,5% | 4% |

Com 60 vídeos em 30 dias, produto de R$ 79,90, custo R$ 28 e frete subsidiado R$ 6: lucro unitário ≈ R$ 35. **Conservador ≈ R$ 270, realista ≈ R$ 3 mil, otimista ≈ R$ 25 mil** (sem ads, devoluções e impostos). A distribuição real é muito desigual: poucos vídeos geram quase tudo. Chegar ao realista costuma levar meses, e muitos não passam do conservador. Como afiliado o cálculo muda: use `--afiliado`.

## O que mais move o resultado (por ordem)
1. **Produto**: margem ≥ 40%, preço R$ 30–120, resolve problema visível, demonstrável em 5 s.
2. **Volume de testes**: 15–20 vídeos por produto antes de desistir.
3. **Gancho**: troque só os 3 primeiros segundos.
4. **Preço/oferta/frete**: cupom e frete grátis mudam conversão mais que edição.
5. **Afiliados**: ofereça comissão e amostra; cada afiliado = mais vídeos que você não grava.

## Painel semanal
| Métrica | Bom sinal | Ação se ruim |
|---|---|---|
| Retenção 3 s | > 60% | trocar gancho |
| Tempo médio assistido | > 50% da duração | encurtar/cortar |
| Cliques no produto / views | > 1% | CTA e preço visíveis |
| Conversão página | > 2% | preço, fotos, avaliações |
| Devoluções | < 5% | rever produto |

Regra: **escalar** vídeo com ≥ 2 vendas orgânicas (reedite com 3 ganchos novos, teste anúncio); **matar** o que tiver < 300 views após 24 h e não tentar de novo o mesmo gancho.
