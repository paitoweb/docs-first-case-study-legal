# Danos Morais - Fluxos

> Diagramas Mermaid da cadeia argumentativa desta matéria.
> Referência: [README.md](README.md) | [Glossário](../../GLOSSARIO.md)

## Cadeia lógica principal — configuração do dano moral

```mermaid
flowchart TD
    F1[Cancelamento + atraso 26h+] --> S1[Situação excepcional]
    F2[Recusa deliberada de hospedagem] --> S1
    F3[Família sem bagagem em país estrangeiro] --> S1
    F4[2 crianças menores - 8 e 12 anos] --> S1
    F5[Viagem de Natal planejada por 1 ano] --> S1

    S1 --> N1[STJ AgInt AREsp 2.150.150-SP: exige situação excepcional]
    N1 --> C1[Conclusão: Ultrapassa mero aborrecimento]

    F4 --> N2[CF art. 227 + ECA arts. 4-5: proteção integral]
    N2 --> C2[Agravante: Vulnerabilidade dos menores]

    C1 --> Q[Quantum: R\$ 10.000/menor + R\$ 7.000/adulto = R\$ 34.000 total]
    C2 --> Q
```

## Elementos de prova do sofrimento

```mermaid
flowchart LR
    R1[Relato: Sofia chorou e ficou apática] --> D[Dano moral demonstrado]
    R2[Relato: Lucas ficou retraído e calado] --> D
    R3[SAC 14:46: Ricardo descreve desespero em tempo real] --> D
    R4[Relato: Mariana ficou desesperada] --> D
    R5[Check-in hotel 23:15 — 12h sem assistência] --> D
```
