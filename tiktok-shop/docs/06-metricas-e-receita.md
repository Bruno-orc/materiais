# Métricas e perspectiva de ganhos

## Rode a calculadora
`python3 scripts/projecao.py --preco 79.90 --custo 28 --comissao 0.06 --videos-dia 2`

## Hipóteses (estimativas minhas, NÃO dados garantidos)
| Cenário | Views/vídeo | Vídeo→produto | Conversão |
|---|---|---|---|
| Conservador | 800 | 0,8% | 2% |
| Realista | 4.000 | 1,2% | 3% |
| Otimista | 20.000 | 1,5% | 4% |

Com 60 vídeos em 30 dias, produto de R$ 79,90 e lucro unitário ~R$ 41: **conservador ≈ R$ 300 de lucro, realista ≈ R$ 3,5 mil, otimista ≈ R$ 30 mil.** Distribuição real é muito desigual: a maioria dos vídeos não vende; poucos vídeos geram quase tudo. Chegar ao realista costuma levar 2–3 meses de iteração, e muitos vendedores não passam do conservador.

Taxas/comissão, frete, devoluções, impostos (MEI/Simples) e ads não estão todos no modelo; confirme as taxas atuais no Seller Center antes de decidir.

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
