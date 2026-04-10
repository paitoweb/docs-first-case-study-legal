# CLAUDE.md

Este arquivo orienta o Claude Code (claude.ai/code) ao trabalhar neste repositório.

## Visão Geral do Projeto

Este é um **projeto jurídico docs-first** (não é um projeto de software). Contém o acervo documental probatório para uma ação judicial de direito do consumidor contra a SkyAtlantic Airlines S.A., referente ao cancelamento do voo de conexão SA 1087 (Lisboa → Barcelona) em 13/12/2025, que deixou uma família de quatro pessoas — incluindo duas crianças — retida em Lisboa sem bagagem e sem assistência.

**Autor:** Ricardo Henrique Oliveira (CPF 341.892.458-72), esposa Mariana e filhos Lucas (12 anos) e Sofia (8 anos).
**Ré:** SkyAtlantic Airlines S.A. (CNPJ 12.345.678/0001-90).

## Estrutura do Repositório

Todos os documentos do caso estão em `documentos/` como PDFs:

| Arquivo | Conteúdo |
|---------|----------|
| `01_confirmacao_reserva.pdf` | Confirmação de reserva / e-ticket (PNR: XKRT47, 4 passageiros, R$ 22.020,60) |
| `02_comunicado_cancelamento.pdf` | E-mail de cancelamento da companhia aérea (13/12, 09:47 horário de Lisboa) |
| `03_reserva_hotel_barcelona.pdf` | Reserva de hotel em Barcelona (12 noites, EUR 3.000, tarifa não reembolsável) |
| `04_recibo_hotel_lisboa_emergencia.pdf` | Recibo do hotel emergencial em Lisboa (EUR 390,08) |
| `05_reserva_passeio_barcelona.pdf` | Passeio perdido na Sagrada Família (EUR 296,00) |
| `06_protocolo_sac.pdf` | Transcrição do chat SAC — companhia recusou hospedagem |
| `07_reclamacao_consumidor_gov.pdf` | Reclamação no consumidor.gov.br (#2025.12.15.0048293, NÃO RESOLVIDA) |
| `08_relato_cliente.pdf` | Relato pessoal do cliente enviado ao advogado (02/01/2026) |
| `09_comprovantes_gastos_extras.pdf` | Comprovantes de gastos extras (EUR 179,10) |

## Fatos-Chave do Caso

- Danos materiais totais pleiteados: **EUR 1.136,08 (~R$ 6.986,89)**
- Companhia aérea ofereceu apenas EUR 300 de reembolso + EUR 400 em créditos para voos futuros (recusado)
- Companhia classificou o cancelamento como "razões operacionais extraordinárias" para limitar obrigações de assistência
- Família ficou sem bagagem (enviada a Barcelona), retida com crianças menores em país estrangeiro
- Resolução administrativa via consumidor.gov.br fracassou — próximo passo é a via judicial

## Enquadramento Jurídico

- **CDC (Código de Defesa do Consumidor)** — responsabilidade objetiva da companhia aérea
- **Resolução ANAC 400** — obrigações de assistência material para cancelamentos/atrasos superiores a 4 horas
- Jurisprudência brasileira rejeita consistentemente "razões operacionais extraordinárias" como excludente de responsabilidade por assistência ao passageiro
- Presença de crianças menores fortalece o pedido de danos morais

## Como Trabalhar Neste Projeto

Ao utilizar as skills `plan-legal-docs` ou `draft-legal-piece`:
- Todas as provas estão em `documentos/` como PDFs — leia-os com o parâmetro `pages`
- O idioma do caso é **português brasileiro**; todos os documentos jurídicos devem ser redigidos em pt-BR
- A metodologia docs-first prevê a criação de uma pasta `docs/` com documentação estruturada do caso (CASO.md, ESTRATEGIA.md, matérias, teses, normas, etc.) antes da redação de qualquer peça jurídica
