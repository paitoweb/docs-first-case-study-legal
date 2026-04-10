# Requisitos Formais

## Propósito

Requisitos formais e procedimentais que a petição inicial deve cumprir,
independentes do mérito argumentativo.

## Requisitos (RF-*)

- `RF-001` Petição inicial deve conter qualificação completa das partes (art. 319, II, CPC; art. 14, Lei 9.099/95).
- `RF-002` Valor da causa obrigatório e dentro do limite de 40 SM para o JEC (art. 3, I, Lei 9.099/95).
- `RF-003` Procuração ad judicia com poderes especiais para representação dos menores.
- `RF-004` Documentos essenciais anexados à inicial (art. 320, CPC).
- `RF-005` Pedido certo e determinado com indicação do valor de cada parcela indenizatória (art. 319, IV, CPC).

## Critérios de Requisito Formal (CS-RF-*)

### CS-RF-001 - Qualificação das partes (RF-001)
- Dado que a ação envolve 4 autores (2 adultos + 2 menores representados) e 1 ré pessoa jurídica
- Quando a petição incluir nome completo, CPF, endereço de todos os autores, certidões de nascimento dos menores, e CNPJ/endereço da ré
- Então o requisito de qualificação está cumprido

### CS-RF-002 - Valor da causa no limite do JEC (RF-002)
- Dado que o limite do JEC é 40 SM (~R\$ 60.720 em 2026)
- Quando o valor da causa (danos materiais + danos morais) for declarado e não ultrapassar o limite
- Então o requisito de valor está cumprido

### CS-RF-003 - Procuração com poderes para menores (RF-003)
- Dado que Lucas (12) e Sofia (8) são incapazes/relativamente incapazes
- Quando os pais outorgarem procuração com cláusula expressa de representação dos filhos menores
- Então o requisito de representação processual está cumprido

### CS-RF-004 - Documentos essenciais (RF-004)
- Dado que a ação se funda em provas documentais (9 PDFs)
- Quando todos os documentos listados em CASO.md forem anexados à inicial
- Então o requisito documental está cumprido

### CS-RF-005 - Pedido determinado (RF-005)
- Dado que se pleiteiam danos materiais (R\$ 6.858,37) e morais (R\$ 34.000,00 — R\$ 10.000/menor + R\$ 7.000/adulto)
- Quando cada parcela for individualizada na petição com base de cálculo e critério de atualização
- Então o requisito de determinação do pedido está cumprido

## Formatação do Tribunal

| Item | Especificação |
|---|---|
| Fonte | Conforme padrão do sistema de peticionamento eletrônico |
| Espaçamento | 1,5 |
| Margens | Superior 3cm, inferior 2cm, esquerda 3cm, direita 2cm |
| Limite de páginas | Não há limite formal no JEC, mas recomenda-se concisão (até 15 páginas) |
| Numeração | Páginas numeradas sequencialmente |

## Assinatura e Protocolo

- Assinatura digital: Sim — certificado digital OAB ou ICP-Brasil
- Sistema de protocolo: **e-SAJ** (portal: esaj.tjsp.jus.br) — requer certificado digital tipo A1
- Formatos aceitos: PDF/A

## Custas e Preparo

- Valor das custas: Isento em 1ª instância no JEC (art. 54, Lei 9.099/95)
- Comprovante de preparo: Dispensado em 1ª instância

## Prazos Formais

| Prazo | Data Limite | Base Legal | Status |
|---|---|---|---|
| Prescrição | 13/12/2030 | CDC art. 27 (5 anos) | Pendente |
