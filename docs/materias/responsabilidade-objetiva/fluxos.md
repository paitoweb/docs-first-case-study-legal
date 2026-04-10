# Responsabilidade Objetiva - Fluxos

> Diagramas Mermaid da cadeia argumentativa desta matéria.
> Referência: [README.md](README.md) | [Glossário](../../GLOSSARIO.md)

## Cadeia lógica principal — TESE-RESP-OBJ-001

```mermaid
flowchart TD
    P1[Premissa: Voo SA 1087 confirmado - 13/12 16:30] --> P2[Premissa: Cancelamento unilateral às 09:47]
    P2 --> P3[Fato: Atraso superior a 26h na chegada ao destino]
    P3 --> N1[Norma: CDC art. 14 - serviço defeituoso]
    N1 --> S1[Subsunção: Cancelamento = defeito do serviço]
    S1 --> C1[Conclusão: Responsabilidade objetiva da ré]
    C1 --> C2[Ônus da ré: provar excludente - art. 14 §3º]
```

## Cadeia lógica — TESE-RESP-OBJ-002

```mermaid
flowchart TD
    P1[Premissa: Transporte aéreo internacional GRU-LIS-BCN] --> D1{Ré invoca Convenção de Montreal?}
    D1 -->|Sim| N1[STF Tema 210: RE 636.331 + ARE 766.618]
    N1 --> S1[Montreal limita apenas danos materiais]
    S1 --> C1[CDC aplica-se integralmente para danos morais]
    D1 -->|Não| C2[Questão superada - CDC aplica-se por padrão]
```
