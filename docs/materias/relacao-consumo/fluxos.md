# Relação de Consumo - Fluxos

> Diagramas Mermaid da cadeia argumentativa desta matéria.
> Referência: [README.md](README.md) | [Glossário](../../GLOSSARIO.md)

## Cadeia lógica principal

```mermaid
flowchart TD
    P1[Premissa: Contrato de transporte aéreo PNR XKRT47] --> P2[Premissa: Autores = pessoas físicas, destinatários finais]
    P1 --> P3[Premissa: Ré = pessoa jurídica fornecedora de serviço]
    P2 --> N1[Norma: CDC art. 2 — conceito de consumidor]
    P3 --> N2[Norma: CDC art. 3, §2º — conceito de fornecedor/serviço]
    N1 --> S1[Subsunção: Relação de consumo configurada]
    N2 --> S1
    P4[Premissa: Lucas 12 anos e Sofia 8 anos] --> N3[Norma: CDC art. 17 — consumidor por equiparação]
    N3 --> S1
    S1 --> C1[Conclusão: Aplicam-se CDC art. 6 VIII inversão do ônus + art. 14 resp. objetiva]
```
