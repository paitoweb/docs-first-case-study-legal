# Danos Materiais

- Prioridade: P0
- Status: Ativa
- Última atualização: 2026-03-26

## Visão Geral

Quantificar de forma precisa e documentada todos os prejuízos patrimoniais sofridos em consequência direta do cancelamento e da falha assistencial. Total pleiteado: EUR 1.115,18 (R\$ 6.858,37 à cotação de 13/12/2025). Todos os valores são comprovados por documentos fiscais.

## Teses (TESE-*)

- `TESE-DANO-MAT-001` Hospedagem emergencial em Lisboa (EUR 390,08) — custo direto e necessário, decorrente exclusivamente da recusa da ré em fornecer acomodação. Comprovado por fatura FAT-2025-089743.
- `TESE-DANO-MAT-002` Diária perdida do hotel em Barcelona (EUR 250,00) — tarifa não reembolsável, cálculo pro rata (EUR 3.000 ÷ 12 noites), check-in impossível em 13/12 devido ao cancelamento. Comprovado pela reserva Booking.com nº 4821.739.205.
- `TESE-DANO-MAT-003` Passeio Sagrada Família perdido (EUR 296,00) — cancelamento do voo às 09:47 impossibilitou tanto o comparecimento (14/12 10:00) quanto o cancelamento gratuito (prazo expirado). Comprovado pela reserva GYG-ES-20251213-847291.
- `TESE-DANO-MAT-004` Gastos extras com alimentação e necessidades (EUR 179,10) — despesas além dos vouchers, necessárias para suprir necessidades básicas de 4 pessoas sem bagagem. Comprovado por notas fiscais FNAC (EUR 119,10) e Cervejaria Ramiro (EUR 60,00).

## Critérios de Suficiência (CS-*)

### CS-DANO-MAT-001 - Hotel emergencial Lisboa (TESE-DANO-MAT-001)
- Dado que existe fatura original do Hotel Ibis Lisboa (FAT-2025-089743) no valor de EUR 390,08, com observação expressa do hotel vinculando a hospedagem ao cancelamento do voo SA 1087
- Quando combinado com a prova de recusa de hospedagem pela ré (SAC 14:44) e o nexo causal direto
- Então o dano material de EUR 390,08 (R\$ 2.399,00) está comprovado com documento idôneo, nexo demonstrado e valor razoável

### CS-DANO-MAT-002 - Diária perdida Barcelona (TESE-DANO-MAT-002)
- Dado que a reserva do Hotel Catalonia (Booking nº 4821.739.205) era de tarifa não reembolsável, com check-in em 13/12/2025, e a família só chegou em 14/12/2025
- Quando o cancelamento do voo impediu a chegada no dia do check-in
- Então o dano material de EUR 250,00 (R\$ 1.537,50) está comprovado pela reserva não reembolsável combinada com o fato do cancelamento

### CS-DANO-MAT-003 - Passeio Sagrada Família (TESE-DANO-MAT-003)
- Dado que o passeio (GYG-ES-20251213-847291) custou EUR 296,00, tinha cancelamento gratuito até 24h antes (deadline: 13/12 10:00), e o cancelamento do voo foi comunicado às 09:47 de 13/12
- Quando a família, retida em Lisboa, não pôde comparecer ao passeio em 14/12 10:00 nem cancelá-lo gratuitamente
- Então o dano de EUR 296,00 (R\$ 1.820,40) está comprovado, com nexo causal direto entre cancelamento e perda

### CS-DANO-MAT-004 - Gastos extras (TESE-DANO-MAT-004)
- Dado que existem dois comprovantes fiscais (FNAC EUR 119,10 e Cervejaria Ramiro EUR 60,00) datados de 13/12/2025, totalizando EUR 179,10
- Quando esses gastos foram necessários para suprir necessidades básicas de 4 pessoas (incluindo 2 crianças) retidas sem bagagem, e os vouchers da ré (EUR 320 total) se mostraram insuficientes
- Então o dano material de EUR 179,10 (R\$ 1.101,47) está comprovado por documentos idôneos com razoabilidade evidente

## Quadro Resumo

| Item | EUR | R\$ (×6,15) | Documento-Prova |
|------|-----|-----------|-----------------|
| Hotel emergencial Lisboa | 390,08 | 2.399,00 | `04_recibo_hotel_lisboa_emergencia.pdf` |
| Diária perdida Barcelona | 250,00 | 1.537,50 | `03_reserva_hotel_barcelona.pdf` |
| Passeio Sagrada Família | 296,00 | 1.820,40 | `05_reserva_passeio_barcelona.pdf` |
| Gastos extras (necessidades) | 119,10 | 732,47 | `09_comprovantes_gastos_extras.pdf` |
| Gastos extras (alimentação) | 60,00 | 369,00 | `09_comprovantes_gastos_extras.pdf` |
| **TOTAL** | **1.115,18** | **6.858,37** | |

## Dependências

- [responsabilidade-objetiva](../responsabilidade-objetiva/) — nexo causal entre cancelamento e danos
- [falha-assistencia](../falha-assistencia/) — a recusa de assistência é causa direta dos danos de hotel emergencial e gastos extras

## Rastreabilidade

- Decisões: [`../../DECISOES.md`](../../DECISOES.md) — D003 (conversão cambial), D004 (cálculo diária Barcelona)
- Requisitos Formais: [`../../requisitos-formais/REQUISITOS_FORMAIS.md`](../../requisitos-formais/REQUISITOS_FORMAIS.md)
- Provas: `03_reserva_hotel_barcelona.pdf`, `04_recibo_hotel_lisboa_emergencia.pdf`, `05_reserva_passeio_barcelona.pdf`, `09_comprovantes_gastos_extras.pdf`

## Fora do Escopo

- Perda de diárias adicionais do hotel Barcelona (apenas 1 noite foi efetivamente perdida)
- Eventual diferença de preço entre o voo original e o voo substituto
- Danos morais (tratados em matéria própria)

## Questões em Aberto

- Nenhuma questão em aberto — todas as decisões pendentes (D004) foram resolvidas
