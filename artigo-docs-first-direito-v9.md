# Docs-First no Direito: Como Documentação Estruturada Transformou a Redação de Peças Jurídicas com IA

*Por Fabricio Farias*

---

No meu artigo anterior — [Docs-First: How Structured Documentation Transformed My Way of Building with AI](link-para-o-artigo-anterior) — mostrei como criei um método em que a documentação lidera o desenvolvimento de software, não o contrário. Em vez de pedir para a IA escrever código a partir de descrições vagas, eu construo primeiro uma estrutura de documentação completa: requisitos, critérios de aceitação, fluxos, decisões arquiteturais. Só depois peço para a IA implementar — e ela faz isso com rastreabilidade, consistência e verificabilidade.

O feedback que recebi me levou a uma pergunta inevitável: **esse método funciona fora do mundo do software?**

A resposta é sim. E o domínio que escolhi para testar foi o Direito.

---

## Por que o Direito?

A escolha não foi aleatória. Sou desenvolvedor há mais de 26 anos, e 14 deles foram dedicados exclusivamente a construir software para o mundo jurídico. Entre 2004 e 2018, fui cofundador e CTO da Audora Tecnologia e Serviços, onde desenvolvemos sistemas de processo eletrônico, gestão de documentos e assinatura digital para órgãos como a Secretaria da Fazenda de Alagoas (com recursos do Banco Mundial), o Tribunal de Contas de Alagoas, Defensorias Públicas, Ministérios Públicos e seccionais da OAB. Conheço bem a dor de quem opera o Direito na prática — e conheço bem também os sistemas que tentam ajudar.

Mas não é só a familiaridade com o domínio que me motivou. É que o fluxo de trabalho jurídico é, na essência, o mesmo do Docs-First. Quando um advogado recebe um caso novo, o que ele faz antes de escrever a petição? Analisa os documentos, identifica as teses, pesquisa jurisprudência, define a estratégia, calcula os valores. Só depois senta para redigir. Isso é **documentação primeiro, implementação depois**. A "implementação", no caso jurídico, é a peça — a petição inicial, o contrato, o parecer.

O problema é que, quando um advogado usa IA para ajudar na redação, o que normalmente acontece é o equivalente ao "vibe coding" no software: ele joga os fatos para a IA e pede "escreva uma petição inicial". O resultado até pode parecer bom à primeira vista, mas tem os mesmos problemas do código gerado sem documentação: inconsistências, argumentos sem fundamento preciso, valores errados, estrutura frágil.

A ideia era criar uma versão adaptada das skills Docs-First para o mundo jurídico e testar com um caso realista.

---

## A Adaptação: De Features para Matérias

No Docs-First para software, a unidade de organização é a **feature** — cada funcionalidade tem seus requisitos (REQ-*), critérios de aceitação (AC-*), fluxos, regras de negócio e notas.

No Direito, a unidade equivalente é a **matéria jurídica** — cada tese argumentativa tem seus fundamentos, normas, jurisprudência e critérios de suficiência. O mapeamento ficou assim:

| Software | Direito |
|----------|---------|
| `features/` | `materias/` |
| REQ-* (Requisito) | TESE-* (Tese jurídica) |
| AC-* (Critério de Aceitação) | CS-* (Critério de Suficiência) |
| NFR-* (Requisito Não-Funcional) | RF-* (Requisito Formal) |
| `flows.md` | `fluxos.md` (cadeia argumentativa) |
| `rules.md` | `normas.md` (legislação + jurisprudência) |
| `notes.md` | `notas.md` (estratégia + riscos) |

Criei duas skills complementares: **plan-legal-docs** (que analisa os documentos brutos e constrói toda a documentação estruturada) e **draft-legal-piece** (que lê a documentação pronta e redige a peça jurídica com rastreabilidade).

---

## O Caso de Teste: Oliveira vs. SkyAtlantic Airlines

Para testar, precisava de um caso realista. Montei um dossiê fictício baseado em casos reais do TJSP e TJMT: uma família de Santos/SP — Ricardo e Mariana Oliveira, com dois filhos menores, Lucas (12 anos) e Sofia (8 anos) — que tem o voo cancelado em conexão em Lisboa, sem assistência adequada da companhia aérea.

O dossiê incluía 9 documentos simulados, exatamente como um advogado receberia do cliente:

1. Confirmação da reserva (e-ticket)
2. E-mail de cancelamento da companhia
3. Reserva do hotel em Barcelona (não-reembolsável)
4. Recibo do hotel emergencial em Lisboa
5. Reserva do passeio perdido (Sagrada Família)
6. Transcrição do atendimento SAC
7. Reclamação no consumidor.gov.br
8. Relato informal do cliente
9. Comprovantes de gastos extras

O ponto de partida era esse: uma pasta com PDFs brutos, sem nenhuma documentação, sem nenhuma análise prévia. Exatamente como um caso novo chega ao escritório.

---

## Fase 1: O Bootstrap — De PDFs Brutos a Documentação Completa

Abri o projeto no WebStorm com o Claude Code no terminal integrado. A estrutura inicial era mínima:

```
meu-caso-aereo/
  .claude/
    skills/
      plan-legal-docs/
      draft-legal-piece/
  documentos/
    01_confirmacao_reserva.pdf
    02_comunicado_cancelamento.pdf
    ...
    09_comprovantes_gastos_extras.pdf
  CLAUDE.md
```

<!-- IMG: screenshot-01-projeto-inicial.png -->
*O projeto no WebStorm: apenas os 9 PDFs na pasta `documentos/` e as duas skills instaladas.*

O primeiro comando foi direto:

```
/plan-legal-docs analise os arquivos em @documentos/ e planeje a
estrutura inicial desse caso
```

O que aconteceu nos 23 minutos seguintes — sim, o Claude trabalhou por 23 minutos ininterruptos — foi impressionante.

A IA leu cada PDF, extraiu os fatos relevantes, identificou as partes, construiu a cronologia, mapeou as teses argumentativas, pesquisou a legislação aplicável, catalogou jurisprudência pertinente, calculou os valores dos danos, e organizou tudo numa estrutura canônica de 38 arquivos.

<!-- IMG: screenshot-02-resultado-bootstrap.png -->
*Resultado do bootstrap: 38 arquivos criados, 16 teses, 16 critérios de suficiência, 5 requisitos formais. À esquerda, a pasta `docs/` gerada. À direita, o resumo da verificação no terminal.*

### A Auditoria — A Skill Se Corrige Antes de Entregar

Com os 38 arquivos gerados, meu próximo passo não foi ler cada um. Foi pedir para a própria IA auditar o que ela acabou de criar:

```
Analisa com cautela a documentação em @docs/ e verifica se existe
alguma pendência.
```

<!-- IMG: screenshot-auditoria-prompt.png -->

A IA disparou dois agentes em paralelo — um para auditar a estrutura e os IDs, outro para auditar a consistência do conteúdo — consumindo mais de 135 mil tokens entre leituras cruzadas. O resultado veio classificado por severidade, exatamente como um linter de código:

**BLOCKER (B01):** A tabela de documentos no CASO.md não mapeava 4 TESEs de fundamentação puramente jurisprudencial — teses que não se apoiam em um documento específico do dossiê, mas em precedentes do STJ e do STF. Sem esse mapeamento, a rastreabilidade ficava incompleta.

**WARNs:** O glossário estava incompleto (faltavam 7 termos usados nas matérias: nexo causal, litisconsórcio, boa-fé processual, correção monetária, súmula, tema de repercussão geral), e o PENDENCIAS.md omitia duas decisões já tomadas (D005 e D006).

**INFOs:** Tudo mais estava consistente — 38/38 arquivos presentes, todos os IDs em formato válido, rastreabilidade CS→TESE e CS-RF→RF em 100%, links internos resolvendo, valores financeiros e datas consistentes entre documentos.

<!-- IMG: screenshot-auditoria-resultado.png -->
*Resultado da auditoria: 1 blocker, 3 warnings, tudo mais OK. A IA classificou cada problema e partiu para a autocorreção.*

A IA não esperou minha instrução — corrigiu o que podia sozinha. Adicionou a tabela complementar no CASO.md mapeando as 4 TESEs jurisprudenciais, completou o glossário com os 7 termos, e verificou que o PENDENCIAS.md estava correto (D005 e D006 são decisões já com status "Ativa", não pendências).

<!-- IMG: screenshot-auditoria-correcoes.png -->
*Autocorreção: CASO.md atualizado com mapeamento das teses jurisprudenciais, GLOSSARIO.md completado com 7 termos técnicos.*

O resumo final veio com uma tabela de verificação — tudo verde — e uma lista clara do que dependia de mim: 3 decisões estratégicas (D001: JEC ou Vara Cível? D002: quantum por autor? D004: diária do hotel em Barcelona?) e 6 pendências documentais (procuração, identidades, comprovante de residência, cotação PTAX, jurisprudência atualizada, confirmação de reembolso).

<!-- IMG: screenshot-auditoria-final.png -->
*Status final: todas as verificações automáticas OK. A IA separou claramente o que ela podia resolver do que dependia do advogado.*

Esse momento foi revelador. A IA gerou 38 arquivos, depois auditou o próprio trabalho, encontrou falhas, corrigiu o que era autocorrigível e entregou para o humano apenas as decisões que exigem julgamento profissional. É o equivalente a um estagiário que monta o dossiê, revisa, corrige os erros formais e deixa na mesa do advogado sênior só as questões estratégicas.

### Resolvendo as Decisões Pendentes

Com a auditoria concluída, era a minha vez. A IA me deixou 3 decisões estratégicas na mesa — e nenhuma delas tinha resposta "certa". Eram decisões de advogado:

```
Sobre as decisões pendentes em @docs/DECISOES.md: Quanto a D001 decido
aceitar a recomendação JEC de Santos/SP. Sobre a D002 decido aceitar a
recomendação R$ 8.000,00. Quanto a D004 decido seguir na linha
conservadora EUR 250.
```

<!-- IMG: screenshot-decisoes-prompt.png -->

A IA aplicou as três decisões e propagou as consequências por 10 arquivos de documentação. O efeito cascata foi imediato: a diária do hotel em Barcelona mudou de EUR 270 para EUR 250 (pro rata), os danos materiais totais caíram de EUR 1.135,18 para EUR 1.115,18, e o valor da causa foi recalculado para R\$ 38.858,37. Cada arquivo afetado — DECISOES.md, CASO.md, ESTRATEGIA.md, INDEX.md, REQUISITOS_FORMAIS.md, PENDENCIAS.md, e 4 arquivos dentro da matéria de danos-materiais — foi atualizado com os novos valores.

<!-- IMG: screenshot-decisoes-propagacao.png -->
*Propagação das decisões: 10 arquivos atualizados em cascata. A diária de Barcelona muda de EUR 270 para EUR 250 e o efeito percorre toda a documentação.*

O resumo final confirmou: todas as 6 decisões (D001–D006) agora com status "Ativa", sem decisões pendentes. Restavam apenas pendências documentais (procuração, identidades, cotação PTAX) e de diligência (pesquisa jurisprudencial, sistema de peticionamento).

<!-- IMG: screenshot-decisoes-resumo.png -->
*Resumo após resolução: 6 decisões ativas, valores recalculados, pendências restantes são documentais.*

Esse foi o primeiro mini-ciclo Docs-First do caso: eu decidi, a IA executou e propagou, e a documentação se manteve consistente de ponta a ponta. Mas o ciclo mais importante — e mais revelador — ainda estava por vir.

---

## O Que Foi Gerado

Vou mostrar os documentos mais relevantes para entender o método. Cada um tem uma função específica no fluxo.

### CASO.md — O Briefing do Caso

O primeiro documento é o CASO.md: a ficha técnica do caso. Ele contém a qualificação das partes, a cronologia dos fatos, a pretensão, o valor da causa, os documentos disponíveis e um mapa de decisões estratégicas pendentes.

<!-- IMG: CASO.png -->
*CASO.md: cronologia de 16 fatos, qualificação de 4 autores + 1 ré, mapa de documentos e decisões estratégicas.*

Repare que este documento foi inteiramente gerado a partir dos PDFs. O Claude leu a confirmação de reserva e extraiu os nomes, CPFs, dados dos voos. Leu o relato do cliente e construiu a cronologia. Leu os comprovantes e calculou os valores. Nenhuma informação foi inventada — tudo tem lastro documental.

### ESTRATEGIA.md — A Tese Central

O ESTRATEGIA.md define o tipo de peça (petição inicial — ação de indenização por danos materiais e morais), o rito (JEC sumaríssimo), a jurisdição (Comarca de Santos), a legitimidade das partes, e — o mais importante — a **estrutura argumentativa**:

<!-- IMG: ESTRATEGIA.png -->
*ESTRATEGIA.md: 7 matérias ordenadas por prioridade, tabela de riscos com mitigações, diagrama da estratégia.*

A IA identificou 7 matérias argumentativas, nesta ordem:

1. **Relação de Consumo** — pré-requisito para aplicar o CDC
2. **Responsabilidade Objetiva** — o fundamento da obrigação de indenizar
3. **Excludente Inaplicável** — antecipar e neutralizar a defesa da companhia
4. **Falha na Assistência** — o ilícito autônomo (recusa de hospedagem)
5. **Danos Materiais** — os prejuízos patrimoniais comprovados
6. **Danos Morais** — o sofrimento além do mero aborrecimento
7. **Tentativa Extrajudicial** — demonstrar boa-fé processual

Cada matéria virou uma subpasta em `materias/` com 4 arquivos: README.md (teses + critérios de suficiência), fluxos.md (cadeia argumentativa em Mermaid), normas.md (legislação + jurisprudência + doutrina + subsunção) e notas.md (estratégia + riscos + orientações de redação).

### Matéria: Danos Morais — Um Exemplo em Detalhe

Para ilustrar a profundidade, vou mostrar a matéria de danos morais completa.

O **README.md** da matéria define 3 teses com IDs rastreáveis:

<!-- IMG: materias/danos-morais/README.png -->
*Matéria danos-morais: 3 teses (TESE-DANO-MORAL-001 a 003), cada uma com critério de suficiência em formato Given/When/Then.*

- **TESE-DANO-MORAL-001**: O conjunto de circunstâncias configura situação excepcional (atraso 26h+, recusa de hospedagem, menores, viagem de Natal)
- **TESE-DANO-MORAL-002**: A presença dos menores é fator de agravamento autônomo
- **TESE-DANO-MORAL-003**: O quantum de R\$ 8.000/autor é adequado segundo o tríplice critério

Cada tese tem um **Critério de Suficiência** (CS-*) em formato Given/When/Then — inspirado nos critérios de aceitação do software. Por exemplo, o CS-DANO-MORAL-001:

> - *Dado que* o atraso foi de 26h+, com 2 crianças (12 e 8 anos), em país estrangeiro, sem bagagem, com recusa documentada de hospedagem
> - *Quando* se comparam com os precedentes do STJ (AgInt no AREsp 2.150.150-SP)
> - *Então* a situação excepcional está configurada

O **normas.md** cataloga toda a fundamentação legal:

<!-- IMG: materias/danos-morais/normas.png -->
*Normas da matéria danos-morais: 8 dispositivos legais, 5 precedentes jurisprudenciais, 3 referências doutrinárias, e tabelas de subsunção (fato × norma × consequência).*

E o **fluxos.md** contém o diagrama da cadeia argumentativa:

<!-- IMG: materias/danos-morais/fluxos.png -->
*Cadeia lógica: fatos → norma → conclusão → quantum. Dois fluxos: configuração do dano moral e prova do sofrimento.*

### DECISOES.md — O Registro Estratégico

O DECISOES.md é o equivalente jurídico dos ADRs (*Architecture Decision Records*) do software. Cada decisão estratégica — jurisdição, quantum, conversão cambial, inclusão ou exclusão de partes — fica registrada com contexto, fundamentação e consequências:

<!-- IMG: DECISOES.png -->
*6 decisões estratégicas registradas: D001 (JEC Santos), D002 (quantum \ 8.000/autor), D003 (conversão PTAX), D004 (diária Barcelona pro rata), D005 (inversão ônus da prova), D006 (não incluir CVC).*

### PENDENCIAS.md — O Que Falta

O PENDENCIAS.md lista tudo que ainda precisa ser feito antes de redigir a peça: documentos faltantes, provas a produzir, informações pendentes do cliente, diligências necessárias, decisões a tomar.

<!-- IMG: PENDENCIAS.png -->
*Pendências: procuração, documentos de identidade, comprovante de residência, cotação PTAX, confirmação do cliente sobre reembolsos.*

Este documento funcionou como meu checklist. Antes de avançar para a redação, resolvi cada pendência: gerei a procuração, os documentos de identidade, o comprovante de residência, a cotação PTAX e a declaração de não recebimento de reembolso. Foram 9 documentos adicionais (do 10 ao 18), todos gerados como PDFs simulados.

As últimas pendências eram de diligência — pesquisa jurisprudencial, sistema de peticionamento e limite do JEC. Pedi para a IA resolver via web e ela fez 5 buscas em paralelo. O achado mais valioso: um precedente da **4ª Vara Cível de Santos** (Proc. 1030576-53.2022.8.26.0562) — caso quase idêntico ao nosso (GRU→LIS→BCN, cancelamento sem aviso, assistência inadequada), mesma comarca, com indenização de R\$ 15.000 por passageiro. Nosso pedido de R\$ 8.000 é metade. A IA atualizou automaticamente `danos-morais/normas.md` com o precedente e `danos-morais/notas.md` com a análise estratégica: "reforça a razoabilidade do pedido". PENDENCIAS.md ficou 100% cumprido.

### REQUISITOS_FORMAIS.md — As Regras do Jogo

No software, os requisitos não-funcionais (NFR-*) definem restrições como performance, segurança, acessibilidade. No Direito, os **requisitos formais** (RF-*) definem o que o tribunal exige: qualificação das partes, valor da causa dentro do limite, procuração com poderes específicos, documentos essenciais, pedido determinado.

<!-- IMG: requisitos-formais/REQUISITOS_FORMAIS.png -->
*5 requisitos formais (RF-001 a RF-005), cada um com critério de suficiência. Inclui regras de formatação do tribunal, assinatura digital e prazos.*

---

## Fase 2: A Redação — De Documentação a Petição

Com a documentação completa e as pendências resolvidas, chegou a hora de testar a segunda skill: **draft-legal-piece**.

A skill funciona assim: antes de escrever qualquer linha, ela lê toda a documentação numa ordem específica (CASO → ESTRATEGIA → GLOSSARIO → DECISOES → INDEX → cada matéria → REQUISITOS_FORMAIS). Depois, redige a petição seguindo a estrutura argumentativa definida na ESTRATEGIA.md, usando apenas teses documentadas, citando apenas normas catalogadas, e inserindo marcadores de rastreabilidade em cada seção.

```
/draft-legal-piece faça o rascunho da petição inicial. Caso precise,
os documentos enviados pelo cliente estão em @documentos/
```

A IA disparou 3 agentes em paralelo — um para verificar a prontidão da documentação, outro para ler todos os documentos na ordem prescrita, outro para ler as 7 matérias com seus fluxos, normas e notas. Verificação: STATUS READY, zero BLOCKERs. Em 6 minutos, gerou dois arquivos: `rascunho-peticao-inicial.md` (250 linhas) e `relatorio-cobertura.md` (168 linhas). Atualizou automaticamente o CRONOGRAMA.md com o progresso.

<!-- IMG: screenshot-draft-execucao.png -->
*A skill lê toda a documentação em ordem prescrita, verifica BLOCKERs, e gera o rascunho com 250 linhas + relatório de cobertura com 168 linhas.*

<!-- IMG: screenshot-draft-peticao.png -->
*A petição gerada no editor: endereçamento ao JEC de Santos, qualificação das 4 partes com referência aos documentos, fundamentação legal.*

O resultado foi uma petição inicial de 34 parágrafos, com 7 blocos de fundamentação jurídica (um para cada matéria documentada), pedidos individualizados e 18 documentos anexados — tudo rastreável à documentação.

Mas o mais importante foi o **relatório de cobertura** gerado automaticamente:

| Métrica | Resultado |
|---------|-----------|
| Cobertura de teses | 16/16 (100%) |
| Cobertura de legislação | 15/15 (100%) |
| Cobertura de jurisprudência | 9/11 (82%) |
| Cobertura de requisitos formais | 5/5 (100%) |
| Cobertura de decisões | 6/6 (100%) |
| Marcadores de rastreabilidade | 12/12 seções (100%) |

Cada seção da petição tem um comentário HTML com os IDs das teses que sustentam aquele argumento — `<!-- Traces: TESE-DANO-MORAL-001 | CS-DANO-MORAL-001 -->`. Isso permite verificar automaticamente se alguma tese ficou de fora ou se algum argumento não tem lastro na documentação.

As 2 omissões de jurisprudência foram intencionais (um precedente do TJMT fora da jurisdição e um julgado do STJ cujo conceito já estava coberto pela citação da Resolução ANAC). As omissões de doutrina também foram intencionais — petições de JEC privilegiam objetividade.

<!-- IMG: screenshot-draft-cobertura.png -->
*Relatório de cobertura: 16/16 teses, 15/15 legislação, 12/12 seções rastreadas, zero argumentos sem rastreabilidade.*

---

## Fase 3: O Ciclo Docs-First — Alteração na Documentação, Reflexo na Peça

Aqui está o momento mais importante do artigo. O que diferencia o Docs-First de simplesmente "pedir para a IA escrever uma petição" é o ciclo: **altera a documentação, depois reflete na peça**.

O relatório de cobertura trouxe uma sugestão interessante: *"Considerar incluir pedido de danos morais individualizados por faixa etária"*. Os menores (Sofia, 8 anos, e Lucas, 12 anos) sofreram de forma diferente dos adultos — Sofia chorou e ficou apática, Lucas ficou retraído. A jurisprudência reconhece tratamento diferenciado.

Decidi aceitar a sugestão. Mas em vez de ir direto à petição e editar os valores, fiz o que o método manda: **alterei a documentação primeiro**.

O prompt:

```
Quero individualizar o quantum de danos morais por faixa etária.
Os menores estavam em situação de vulnerabilidade agravada — a Sofia
chorou, o Lucas ficou apático, ficaram 26h sem roupas em país
estrangeiro. Quero pedir R$ 10.000 para cada menor e R$ 7.000 para
cada adulto. Registre essa decisão no DECISOES.md como D007,
substituindo a D002. Crie um plano para alterar apenas a documentação
em @docs/ — não altere a petição ainda.
```

A última frase é a chave: **"não altere a petição ainda"**.

O Claude executou o plano e atualizou **9 arquivos de documentação**:

1. **DECISOES.md** — D007 registrada, D002 marcada como "Superada"
2. **CASO.md** — pretensão e valor da causa atualizados
3. **ESTRATEGIA.md** — pedidos reformulados
4. **PENDENCIAS.md** — referências à D002 atualizadas
5. **materias/INDEX.md** — descrição da matéria danos-morais atualizada
6. **materias/danos-morais/README.md** — TESE-003 e CS-003 reescritos com fundamentação para individualização
7. **materias/danos-morais/fluxos.md** — diagrama Mermaid atualizado
8. **materias/danos-morais/notas.md** — riscos e orientações de redação revisados
9. **requisitos-formais/REQUISITOS_FORMAIS.md** — CS-RF-005 com novos valores

<!-- IMG: screenshot-d007-propagacao.png -->
*O plano da D007: 9 arquivos de documentação atualizados antes de tocar na petição. D002 marcada como "Superada", valores recalculados em cascata.*

| | Antes (D002) | Depois (D007) |
|---|---|---|
| Lucas (12 anos) | R$ 8.000 | R$ 10.000 |
| Sofia (8 anos) | R$ 8.000 | R$ 10.000 |
| Ricardo | R$ 8.000 | R$ 7.000 |
| Mariana | R$ 8.000 | R$ 7.000 |
| Total morais | R$ 32.000 | R$ 34.000 |
| Valor da causa | R$ 38.858,37 | R$ 40.858,37 |
| Arquivos alterados | — | 9 (documentação) |

Repare que a petição não foi tocada até este ponto. Os 9 arquivos alterados são todos documentação. Só depois que a documentação estava consistente, pedi para refletir na peça:

```
A documentação foi atualizada com a decisão D007. Atualize o rascunho
da petição para refletir as alterações. Mantenha os marcadores de
rastreabilidade e referencie D007.
```

O Claude atualizou a seção de danos morais com argumentação diferenciada para menores e adultos, ajustou os pedidos (R\$ 10.000 × 2 + R\$ 7.000 × 2 = R\$ 34.000), corrigiu o valor da causa (R\$ 40.858,37) e adicionou a referência à D007 nos marcadores de rastreabilidade.

O relatório de cobertura pós-alteração:

| Métrica | Antes | Depois |
|---------|-------|--------|
| Cobertura de teses | 16/16 (100%) | 16/16 (100%) |
| Cobertura de decisões | 6/6 (D002) | 6/6 (D007) |
| Valor da causa | R$ 38.858,37 | R$ 40.858,37 |
| Dentro do JEC? | Sim | Sim (< R$ 64.840) |

100% de cobertura mantida. O ciclo fechou: decisão estratégica → documentação → peça → verificação.

<!-- IMG: screenshot-cobertura-pos-d007.png -->
*Relatório de cobertura pós-D007: 16/16 teses mantidas, sugestão de individualização marcada como IMPLEMENTADO, rastreabilidade D002→D007 atualizada.*

---

## A Petição Final

A petição gerada tem 34 parágrafos, estruturada em: Endereçamento → Qualificação → Fatos → Direito (7 blocos, um por matéria) → Pedidos → Valor da Causa → Documentos → Fechamento. São 4 autores qualificados (2 adultos + 2 menores representados), 7 subseções de fundamentação jurídica correspondentes às 7 matérias documentadas, pedidos individualizados com danos morais diferenciados por faixa etária, valor da causa de R\$ 40.858,37 e 18 documentos anexados.

Mas a petição ainda tinha campos genéricos na qualificação das partes — referências como `[consta do doc. 10]` nos pontos onde deviam constar RG, data de nascimento, profissão e endereço. Pedi para a IA substituir esses campos com os dados reais. Ela voltou aos PDFs de identidade (docs 10 a 14), extraiu os dados via `pdftotext`, e preencheu cada campo: Ricardo Henrique Oliveira, engenheiro civil, nascido em 15/03/1985, RG nº 42.831.567-8 SSP/SP, residente na Rua Euclides da Cunha, 247, Apto. 82, Boqueirão, Santos/SP — e assim para cada membro da família.

<!-- IMG: screenshot-peticao-qualificacao.png -->
*Qualificação completa: a IA leu os PDFs de identidade e substituiu os placeholders pelos dados reais de cada parte.*

O ciclo fechou por completo: os PDFs de identidade alimentaram a documentação no bootstrap, a documentação guiou a petição, e os mesmos PDFs voltaram no final para preencher os dados pessoais. Cada citação de fato referencia o documento de prova. Cada argumento jurídico tem marcador de rastreabilidade para a tese correspondente. Cada valor tem fundamentação na documentação. Nada foi inventado.

---

## O Que Aprendi

### 1. O método funciona fora do software

A estrutura conceitual do Docs-First — documentação como fonte de verdade, implementação como derivado — é agnóstica ao domínio. O mapeamento para o Direito foi natural: features viraram matérias, requisitos viraram teses, critérios de aceitação viraram critérios de suficiência, fluxos viraram cadeias argumentativas.

### 2. A documentação funciona como guardrail

Quando alterei o quantum dos danos morais (D007), a documentação imediatamente me fez verificar: o novo valor da causa continua dentro do teto do JEC? Os critérios de suficiência estão atualizados? A fundamentação sustenta a diferenciação? Sem essa camada, a alteração seria feita diretamente na petição, sem verificação sistematizada.

### 3. Rastreabilidade muda tudo

No software, rastreabilidade significa saber que cada linha de código implementa um requisito documentado. No Direito, significa saber que cada argumento da petição sustenta uma tese documentada, fundamentada por norma catalogada, com jurisprudência mapeada. O relatório de cobertura é o teste automatizado do advogado.

### 4. A IA trabalha melhor com estrutura

O Claude com a skill gerou uma petição significativamente melhor do que geraria sem ela. Não porque a IA ficou "mais inteligente", mas porque a documentação estruturada deu a ela o contexto completo, a ordem argumentativa, os limites de atuação e os critérios de verificação. É a mesma IA — com documentação melhor.

### 5. O advogado continua no comando

Em nenhum momento a IA tomou decisões estratégicas sozinha. Ela sugeriu a individualização do quantum (D007), mas quem decidiu aceitar fui eu. Quem definiu os valores (R\$ 10.000/menor, R\$ 7.000/adulto) fui eu. A IA executou a decisão, propagou pela documentação, refletiu na peça e verificou a consistência. O advogado decide, a IA executa e verifica.

---

## Próximos Passos

As skills estão disponíveis como open-source em [link-para-o-repositório]. Elas cobrem três tipos de peça jurídica: petições (contencioso), contratos e pareceres.

Se você é advogado e quer testar, o setup é simples: instale as skills na pasta `.claude/skills/` do seu projeto, coloque os documentos do caso numa pasta, e rode o bootstrap. A documentação gerada é o ponto de partida — você pode ajustá-la antes de redigir a peça.

Se você trabalha em outro domínio — medicina, engenharia, consultoria — e acha que o método pode se aplicar, provavelmente pode. A essência é sempre a mesma: **documente primeiro, implemente depois, verifique sempre**.

---

*As skills plan-legal-docs e draft-legal-piece foram criadas com o auxílio da skill-creator, parte do ecossistema Docs-First. O caso de teste utiliza dados inteiramente fictícios — qualquer semelhança com casos reais é baseada em jurisprudência pública.*

*Este artigo foi escrito com o auxílio do Claude (Anthropic), seguindo o próprio método Docs-First: o conteúdo foi documentado antes de ser redigido.*
