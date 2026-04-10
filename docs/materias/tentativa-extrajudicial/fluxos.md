# Tentativa de Solução Extrajudicial - Fluxos

> Diagramas Mermaid da cadeia argumentativa desta matéria.
> Referência: [README.md](README.md) | [Glossário](../../GLOSSARIO.md)

## Cronologia da tentativa de solução

```mermaid
flowchart TD
    E1[13/12/2025: Atendimento SAC - protocolo SAC-2025-1213-048721] --> E2[Ré oferece: vouchers + reacomodação]
    E2 --> E3[Ré recusa hospedagem]
    E3 --> E4[15/12/2025: Reclamação consumidor.gov.br nº 2025.12.15.0048293]
    E4 --> E5[22/12/2025: Resposta da ré — EUR 300 reembolso + EUR 400 crédito futuro]
    E5 --> E6[Consumidor avalia: nota 1/5 — NÃO RESOLVIDA]
    E6 --> E7[02/01/2026: Cliente procura advogado]
    E7 --> C1[Conclusão: Via administrativa esgotada — boa-fé demonstrada]
```

## Inadequação da proposta

```mermaid
flowchart LR
    D1[Danos documentados: EUR 1.135,18] --> C1[Proposta da ré: EUR 300 reembolso]
    C1 --> R1[Cobre apenas 26% dos danos materiais]
    D2[Danos morais: não mencionados pela ré] --> R2[Nenhuma compensação oferecida]
    C2[EUR 400 em crédito para voos futuros] --> R3[Não é compensação — obriga novo contrato com a ré]
    R1 --> F[Proposta manifestamente inadequada]
    R2 --> F
    R3 --> F
```
