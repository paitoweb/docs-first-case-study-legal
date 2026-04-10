# Docs-First no Direito

Estudo de caso sobre uso de documentação estruturada como fonte de verdade para gerar uma petição inicial com apoio de IA.

O projeto demonstra uma adaptação do método docs-first, originalmente usado em desenvolvimento de software, para um fluxo jurídico: primeiro os documentos brutos são analisados e transformados em documentação verificável; depois a peça jurídica é redigida a partir dessa base; por fim, a cobertura entre teses, normas, decisões e pedidos é auditada.

## Artigo no Medium

Este repositório acompanha o artigo **"Docs-First no Direito: Como Documentação Estruturada Transformou a Redação de Peças Jurídicas com IA"**.

Enquanto a URL pública da versão jurídica no Medium não estiver registrada neste README, o artigo anterior que apresenta o método Docs-First está disponível em: [Docs-First: How Structured Documentation Transformed My Way of Building with AI](https://medium.com/@fabricio_12873/docs-first-no-direito-como-documenta%C3%A7%C3%A3o-estruturada-transformou-a-reda%C3%A7%C3%A3o-de-pe%C3%A7as-jur%C3%ADdicas-com-c750c4fd50b3).

![Cover](cover.png)

> Aviso: este repositório usa um caso fictício, criado para fins de estudo e demonstração. Nomes, documentos, CPFs, CNPJ, números de processos internos e demais dados do dossiê são simulados. O conteúdo não constitui orientação jurídica.

## Contexto

O caso simulado envolve a família Oliveira contra a SkyAtlantic Airlines S.A., em razão do cancelamento do voo de conexão SA 1087, Lisboa -> Barcelona, em 13/12/2025.

A narrativa jurídica considera:

- cancelamento de voo internacional em conexão;
- atraso superior a 26 horas;
- recusa de hospedagem pela companhia aérea;
- família com duas crianças menores em país estrangeiro;
- bagagens enviadas ao destino final, sem acesso pela família;
- despesas emergenciais e perda de reservas não reembolsáveis;
- tentativa extrajudicial frustrada via SAC e consumidor.gov.br.

O objetivo final do dossiê é sustentar uma petição inicial de ação de indenização por danos materiais e morais perante o Juizado Especial Cível de Santos/SP.

## O Que Este Repositório Contém

| Caminho | Conteúdo |
|---|---|
| [`docs/`](docs/) | Documentação estruturada do caso em Markdown: briefing, estratégia, decisões, matérias, requisitos formais e relatórios |
| [`documentos/`](documentos/) | Dossiê probatório simulado em PDF/Markdown/PNG |
| [`docs-imgs/`](docs-imgs/) | Versões renderizadas em PNG dos documentos Markdown |
| [`docs-pdfs/`](docs-pdfs/) | Versões renderizadas em PDF dos documentos Markdown |
| [`prompts/`](prompts/) | Capturas das rodadas de interação usadas no estudo de caso |
| [`scripts/`](scripts/) | Scripts auxiliares para renderizar a documentação em PDF e PNG |
| [`CLAUDE.md`](CLAUDE.md) | Orientações do projeto para agentes de IA |
| [`artigo-docs-first-direito-v9.md`](artigo-docs-first-direito-v9.md) | Texto-base do artigo que apresenta o experimento |

## Resultado Gerado

A documentação final organiza o caso em uma estrutura jurídica rastreável:

- 42 arquivos Markdown em `docs/`;
- 18 documentos numerados no dossiê probatório;
- 7 matérias jurídicas;
- 16 teses jurídicas documentadas;
- 5 requisitos formais;
- 7 decisões estratégicas registradas;
- rascunho de petição inicial;
- relatório de cobertura da petição.

A petição final está em [`docs/relatorios/rascunho-peticao-inicial.md`](docs/relatorios/rascunho-peticao-inicial.md). O relatório de verificação está em [`docs/relatorios/relatorio-cobertura.md`](docs/relatorios/relatorio-cobertura.md).

## Estrutura Docs-First

No método docs-first, a documentação não é um subproduto da peça. Ela é a base que controla a redação.

Neste estudo, o mapeamento entre software e Direito foi:

| Software | Direito |
|---|---|
| `features/` | `materias/` |
| Requisito | Tese jurídica |
| Critério de aceitação | Critério de suficiência |
| Requisito não funcional | Requisito formal |
| Fluxo | Cadeia argumentativa |
| Regras | Normas, jurisprudência e doutrina |
| ADR | Decisão estratégica jurídica |
| Teste/cobertura | Relatório de rastreabilidade da petição |

Cada matéria jurídica tem sua própria pasta em [`docs/materias/`](docs/materias/), com:

- `README.md`: teses e critérios de suficiência;
- `fluxos.md`: cadeia argumentativa;
- `normas.md`: legislação, jurisprudência, doutrina e subsunção;
- `notas.md`: riscos, estratégia e orientações de redação.

As matérias do caso são:

1. relação de consumo;
2. responsabilidade objetiva;
3. excludente inaplicável;
4. falha na assistência;
5. danos materiais;
6. danos morais;
7. tentativa extrajudicial.

## Caminho de Leitura

Para entender o projeto em ordem, comece por:

1. [`docs/index.md`](docs/index.md) - índice da documentação;
2. [`docs/CASO.md`](docs/CASO.md) - briefing do caso, partes, fatos, documentos e pretensão;
3. [`docs/ESTRATEGIA.md`](docs/ESTRATEGIA.md) - tese central, ordem argumentativa e riscos;
4. [`docs/DECISOES.md`](docs/DECISOES.md) - decisões estratégicas, incluindo a individualização do dano moral por faixa etária;
5. [`docs/materias/INDEX.md`](docs/materias/INDEX.md) - índice das matérias jurídicas;
6. [`docs/requisitos-formais/REQUISITOS_FORMAIS.md`](docs/requisitos-formais/REQUISITOS_FORMAIS.md) - requisitos formais da petição;
7. [`docs/relatorios/rascunho-peticao-inicial.md`](docs/relatorios/rascunho-peticao-inicial.md) - rascunho final da peça;
8. [`docs/relatorios/relatorio-cobertura.md`](docs/relatorios/relatorio-cobertura.md) - verificação de cobertura e rastreabilidade.

## Números do Caso

| Item | Valor |
|---|---:|
| Danos materiais | R$ 6.858,37 |
| Danos morais | R$ 34.000,00 |
| Valor da causa | R$ 40.858,37 |
| Quantum para cada menor | R$ 10.000,00 |
| Quantum para cada adulto | R$ 7.000,00 |
| Total de teses cobertas na petição | 16/16 |
| Requisitos formais cobertos | 5/5 |
| Decisões estratégicas cobertas | 6/6 ativas |
| Seções com marcadores de rastreabilidade | 12/12 |

## Rastreabilidade

A petição foi redigida com marcadores HTML que conectam cada seção aos documentos de origem, teses, critérios de suficiência, requisitos formais e decisões estratégicas.

Exemplo:

```html
<!-- Traces: TESE-DANO-MORAL-001 | CS-DANO-MORAL-001 | D007 -->
```

Esse padrão permite verificar se:

- toda tese documentada foi usada ou conscientemente omitida;
- todo pedido tem base em decisão, requisito formal ou matéria jurídica;
- valores e fundamentos permanecem consistentes quando a documentação muda;
- a peça não introduz argumentos sem lastro na documentação.

## Ciclo Demonstrado

O artigo-base descreve três fases principais:

1. **Bootstrap documental**: os PDFs simulados em `documentos/` são transformados em documentação estruturada em `docs/`.
2. **Redação guiada por documentação**: a petição é criada a partir de `CASO.md`, `ESTRATEGIA.md`, `DECISOES.md`, matérias e requisitos formais.
3. **Alteração docs-first**: a decisão D007 individualiza os danos morais por faixa etária, primeiro alterando a documentação e só depois refletindo a mudança na petição.

O ponto central do estudo é que a peça jurídica passa a ser derivada de uma base organizada, auditável e versionável, em vez de ser um texto isolado.

## Regenerar PDFs e PNGs

Os arquivos em `docs-pdfs/` e `docs-imgs/` podem ser regenerados a partir de `docs/`.

Para PDFs:

```bash
python3 scripts/render_docs_to_pdf.py --source docs --output docs-pdfs
```

Dependências Python usadas pelo script:

```bash
python3 -m pip install --user markdown beautifulsoup4 reportlab
```

Para PNGs:

```bash
python3 scripts/render_docs_to_png.py --source docs --output docs-imgs
```

O render de PNG usa Python para montar os HTMLs temporários e Swift/WebKit para capturar as imagens. Ele foi pensado para ambiente macOS.

## Uso com Agentes de IA

O arquivo [`CLAUDE.md`](CLAUDE.md) descreve o contexto do projeto para agentes de IA. No experimento relatado no artigo, foram usadas duas skills complementares:

- `plan-legal-docs`: analisa documentos brutos e cria a documentação estruturada;
- `draft-legal-piece`: lê a documentação e redige a peça com rastreabilidade.

As skills são parte do experimento descrito no artigo. Este repositório concentra o estudo de caso, o dossiê simulado, a documentação produzida, os renders e a peça resultante.

## Sobre o Artigo

O texto-base do artigo está em [`artigo-docs-first-direito-v9.md`](artigo-docs-first-direito-v9.md). Ele explica a motivação, o método, as decisões do experimento e as conclusões:

- o método docs-first funciona fora do software;
- documentação atua como guardrail;
- rastreabilidade muda a qualidade da revisão;
- a IA trabalha melhor quando recebe estrutura;
- o profissional continua tomando as decisões estratégicas.

## Licença e Responsabilidade

Este repositório é um material educacional e experimental. Antes de reutilizar a estrutura em casos reais, revise criticamente a documentação, atualize legislação e jurisprudência, valide requisitos formais do tribunal competente e submeta a peça a um profissional habilitado.
