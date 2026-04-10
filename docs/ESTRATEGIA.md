# Estratégia

## Tipo de Peça

Petição Inicial — Ação de Indenização por Danos Materiais e Morais

## Rito / Modalidade

Rito sumaríssimo — Juizado Especial Cível (Lei 9.099/95)

## Competência / Jurisdição

JEC da Comarca de Santos/SP — foro do domicílio do consumidor (art. 101, I, CDC).

## Legitimidade

- **Ativa**: Ricardo, Mariana (autores próprios), Lucas e Sofia (representados pelos pais). Todos são consumidores lesados pelo mesmo fato (CDC art. 2). Crianças têm direito autônomo a indenização por danos morais.
- **Passiva**: SkyAtlantic Airlines S.A. — fornecedora do serviço de transporte aéreo (CDC art. 3). CVC não incluída como litisconsorte (não participou do cancelamento nem da falha assistencial — ver [D006 em DECISOES.md](DECISOES.md)).

## Estrutura Argumentativa

A construção segue lógica cumulativa — cada matéria prepara a seguinte:

1. **[Relação de Consumo](materias/relacao-consumo/)** — pressuposto: enquadra no CDC
2. **[Responsabilidade Objetiva](materias/responsabilidade-objetiva/)** — atribuição: ré responde sem culpa
3. **[Excludente Inaplicável](materias/excludente-inaplicavel/)** — contra-argumentação: neutraliza defesa previsível
4. **[Falha na Assistência](materias/falha-assistencia/)** — ilícito autônomo: violação da Res. ANAC 400
5. **[Danos Materiais](materias/danos-materiais/)** — quantificação: EUR 1.115,18 documentados
6. **[Danos Morais](materias/danos-morais/)** — extrapatrimonial: situação excepcional com menores
7. **[Tentativa Extrajudicial](materias/tentativa-extrajudicial/)** — boa-fé: via administrativa esgotada

## Ordem dos Pedidos

1. Inversão do ônus da prova (art. 6, VIII, CDC)
2. Condenação em danos materiais: R\$ 6.858,37, com correção monetária desde cada desembolso e juros de mora de 1% a.m. desde a citação
3. Condenação em danos morais: R\$ 10.000,00 por menor e R\$ 7.000,00 por adulto (R\$ 34.000,00 total), com correção monetária desde o arbitramento (Súmula 362/STJ) e juros de mora desde o evento danoso (Súmula 54/STJ)
4. Condenação da ré em custas e honorários (se Vara Cível) ou sem condenação em 1ª instância (se JEC)

## Riscos e Mitigações

| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| Ré alega força maior com documentação técnica | Média | Alto | TESE-EXCLUDENTE-001 (fortuito interno) + TESE-EXCLUDENTE-002 (assistência devida de qualquer forma) |
| Juiz aplica Convenção de Montreal para danos morais | Baixa | Alto | TESE-RESP-OBJ-002 (STF Tema 210 — Montreal só limita danos materiais) |
| Juiz considera "mero aborrecimento" | Média-Baixa | Muito Alto | TESE-DANO-MORAL-001 (situação excepcional: 26h, menores, sem bagagem, recusa dolosa) |
| Ré impugna gastos extras como desnecessários | Baixa | Baixo | Comprovantes detalhados, itens básicos, valor modesto (EUR 179,10/4 pessoas) |

## Decisões Estratégicas

Ver registro completo em [`DECISOES.md`](DECISOES.md).

## Diagrama da Estratégia

```mermaid
flowchart TD
    A[Caso: Cancelamento voo SA 1087] --> B[Relação de Consumo]
    B --> C[Responsabilidade Objetiva]
    C --> D[Excludente Inaplicável]
    D --> E[Falha na Assistência]
    E --> F[Danos Materiais]
    E --> G[Danos Morais]
    F --> H[Pedidos]
    G --> H
    I[Tentativa Extrajudicial] --> H
```
