# Danos Materiais - Fluxos

> Diagramas Mermaid da cadeia argumentativa desta matéria.
> Referência: [README.md](README.md) | [Glossário](../../GLOSSARIO.md)

## Cadeia lógica principal — nexo causal dos 4 danos

```mermaid
flowchart TD
    F0[Fato gerador: Cancelamento voo SA 1087 em 13/12/2025] --> D1[Dano 1: Hotel emergencial Lisboa - EUR 390,08]
    F0 --> D2[Dano 2: Diária perdida Barcelona - EUR 250,00]
    F0 --> D3[Dano 3: Passeio Sagrada Família - EUR 296,00]
    F0 --> D4[Dano 4: Gastos extras - EUR 179,10]

    FA[Agravante: Ré recusou hospedagem] --> D1
    FA --> D4

    D1 --> T[Total: EUR 1.115,18 = R\$ 6.858,37]
    D2 --> T
    D3 --> T
    D4 --> T

    T --> N1[Norma: CDC art. 6 VI — reparação integral]
    T --> N2[Norma: CC arts. 402-403 — dano emergente + nexo causal]
```

## Fluxo de comprovação — TESE-DANO-MAT-003 (Sagrada Família)

```mermaid
flowchart TD
    P1[Passeio agendado: 14/12 às 10:00] --> P2[Cancelamento gratuito: até 13/12 às 10:00]
    P3[Cancelamento do voo: 13/12 às 09:47] --> P4[Família em Lisboa — impossível comparecer]
    P3 --> P5[Ciência efetiva: ~12:00 — após deadline de cancelamento]
    P4 --> C1[Resultado: EUR 296,00 perdidos]
    P5 --> C1
```
