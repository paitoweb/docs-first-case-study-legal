# Falha na Assistência Material - Fluxos

> Diagramas Mermaid da cadeia argumentativa desta matéria.
> Referência: [README.md](README.md) | [Glossário](../../GLOSSARIO.md)

## Cadeia lógica principal — TESE-FALHA-ASSIST-001

```mermaid
flowchart TD
    P1[Premissa: Atraso superior a 26h com pernoite] --> P2[Premissa: Família com 2 crianças menores]
    P2 --> N1[Norma: Res. ANAC 400, art. 21 — hospedagem obrigatória]
    P1 --> N1
    N1 --> S1[Subsunção: Hospedagem era obrigatória]
    P3[Fato: Ré recusou hospedagem - SAC 14:44] --> S2[Confissão documental da recusa]
    S1 --> C1[Conclusão: Violação do art. 21 da Res. ANAC 400]
    S2 --> C1
    C1 --> C2[Consequência: Família pagou hotel por conta própria - EUR 390,08]
```

## Cadeia lógica — TESE-FALHA-ASSIST-002

```mermaid
flowchart TD
    P1[Fato: Vouchers EUR 320 total para 4 pessoas] --> P2[Fato: Gastos extras EUR 179,10 além dos vouchers]
    P2 --> S1[Subsunção: Vouchers foram insuficientes para necessidades básicas]
    P3[Fato: Família sem bagagem — compras emergenciais de roupa e higiene] --> S1
    S1 --> C1[Conclusão: Assistência material inadequada — CDC art. 20]
```

## Cadeia lógica — TESE-FALHA-ASSIST-003

```mermaid
flowchart TD
    P1[Fato: Voo cancelado — passageiros ficam em Lisboa] --> P2[Fato: Bagagens seguem para Barcelona]
    P2 --> S1[Subsunção: Separação passageiros/bagagens por falha da ré]
    S1 --> N1[Norma: Res. ANAC 400, art. 21 — dever de assistência abrangente]
    N1 --> C1[Conclusão: Família ficou sem pertences por mais de 24h]
    C1 --> C2[Agravante: Crianças sem roupas, higiene, brinquedos]
```
