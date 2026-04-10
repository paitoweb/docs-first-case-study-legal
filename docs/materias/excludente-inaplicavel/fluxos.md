# Excludente Inaplicável - Fluxos

> Diagramas Mermaid da cadeia argumentativa desta matéria.
> Referência: [README.md](README.md) | [Glossário](../../GLOSSARIO.md)

## Cadeia lógica principal — TESE-EXCLUDENTE-001

```mermaid
flowchart TD
    P1[Premissa: Ré alega 'questões operacionais'] --> P2[Fato: Alegação genérica, sem especificação da causa]
    P2 --> N1[Norma: CDC art. 14, §3º — ônus da prova é da ré]
    N1 --> S1[Subsunção: Ré não comprovou a causa concreta]
    P3[Premissa: Problemas operacionais = risco da atividade] --> N2[Norma: STJ REsp 1.584.465/MG — fortuito interno]
    N2 --> S2[Subsunção: Fortuito interno não exclui responsabilidade]
    S1 --> C1[Conclusão: Excludente não configurada]
    S2 --> C1
```

## Cadeia lógica — TESE-EXCLUDENTE-002

```mermaid
flowchart TD
    P1[Premissa: Ré recusou hospedagem alegando 'razões extraordinárias'] --> P2[Fato: Confissão no SAC - 14:44]
    P2 --> N1[Norma: Res. ANAC 400, arts. 20-28 — assistência obrigatória]
    N1 --> S1[Subsunção: Causa do cancelamento é irrelevante para assistência]
    S1 --> C1[Conclusão: Recusa de assistência é ilícito autônomo]
    C1 --> C2[Consequência: Agrava danos materiais e morais]
```
