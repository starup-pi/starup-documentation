---
document_id: "DOC-PI-05-STARUP-B33563055168"
title: "StarUP — Documentação do Projeto Integrador | 2.0"
version: "2.0.0"
status: "Em revisão"
created_at: "2026-12-02"
updated_at: "2026-12-02"
authors:
  - name: "João Pedro"
    role: "CTO / Líder Técnico"
  - name: "Luís Augusto"
    role: "Desenvolvedor Backend"
  - name: "Victor Torres"
    role: "Desenvolvedor Frontend"
  - name: "Marlio Ramos"
    role: "Líder de Documentação"
  - name: "Guilherme Ramos"
    role: "Líder de UX/UI e Desenvolvedor Backend"
  - name: "Giseli Felix"
    role: "Apresentação, Apoio Geral, Figma e Documentação"
domain: "Matchmaking e validação comercial de startups"
tech_stack: ["HTML", "CSS", "JavaScript", "PWA", "Python", "Django", "Django REST Framework", "PostgreSQL", "Redis (conforme configuração)", "Git", "GitHub", "pytest", "Node.js", "Vercel", "Render", "Matchmaking por regras", "Simulação de contratação"]
compliance_standards: ["IEEE 830", "ISO/IEC 25010", "RESTful OpenAPI 3.0"]
project_id: "PI-05-STARUP"
product_version: "2.0"
document_type: "HISTORICO_CONSOLIDADO"
source_scope: "Consolidação documental; evidências e limites no conteúdo"
---

# StarUP — Documentação do Projeto Integrador | 2.0

**Acesso rápido:** [17 módulos completos](docs/README.md) · [Equipe — módulo 16](docs/16-equipe-github/README.md) · [Arquivos acadêmicos](entrega-parte-2/arquivos/README.md) · [Entrega Parte 2](entrega-parte-2/README.md).

## Relatório da documentação — regras de negócios e tecnologias usadas no PI (High Tech)

[**Ler relatório no GitHub**](entrega-parte-2/tecnica/regras-de-negocio-e-high-tech.md) · [PDF para entrega](entrega-parte-2/arquivos/StarUP_Relatorio_Regras_de_Negocio_e_High_Tech_2.0.pdf) · [Word editável](entrega-parte-2/arquivos/StarUP_Relatorio_Regras_de_Negocio_e_High_Tech_2.0.docx).

## Estado verificado do produto — 02/12/2026

**Ranking por regras e simulação de contratação** confirmados no código publicado. ML treinado e gateway financeiro real não identificados na main. [Inspeção e commits](entrega-parte-2/tecnica/inspecao-github.md) · [Manual](docs/15-documentacao-academica/manual-usuario.md) · [Relatório V&V](entrega-parte-2/qualidade/relatorio-verificacao-validacao.md).

## Especificação técnica e auditoria Docs-as-Code

- [Especificação mestre](entrega-parte-2/docs-as-code/README.md) · [60 requisitos da rubrica](entrega-parte-2/docs-as-code/matriz-da-rubrica.md) · [Artefatos da entrega](entrega-parte-2/docs-as-code/artefatos.md).

<!-- STARUP-PARTE-2-2026-12-02 -->
## Entrega Parte 2 — atualização de 02/12/2026

[**Acessar todos os artefatos atualizados**](entrega-parte-2/README.md) · [Registro vigente](entrega-parte-2/atualizacao-vigente.md)

- [Lean Canvas](entrega-parte-2/negocio/lean-canvas.md) e [Business Model Canvas](entrega-parte-2/negocio/business-model-canvas.md).
- [Canvas de monetização](entrega-parte-2/negocio/canvas-de-monetizacao.md) e [análise financeira](entrega-parte-2/negocio/modelo-de-monetizacao.md).
- [Plano de negócio](entrega-parte-2/negocio/plano-de-negocio.md), [Go-to-Market](entrega-parte-2/negocio/go-to-market.md) e [TAM, SAM e SOM](entrega-parte-2/negocio/tam-sam-som.md).
- [Regras de negócio e High Tech](entrega-parte-2/tecnica/regras-de-negocio-e-high-tech.md), [arquitetura, APIs, banco e governança](entrega-parte-2/tecnica/README.md).
- [Relatório de execução dos testes](entrega-parte-2/qualidade/relatorio-de-execucao-dos-testes.md), [evidências](entrega-parte-2/qualidade/indice-de-evidencias.md) e [avaliação acadêmica](entrega-parte-2/avaliacao/README.md).

A versão permanece **2.0**. Os 17 módulos, 521 entregáveis catalogados e 175 registros históricos são preservados. Os novos anexos públicos estão em `entrega-parte-2/`; o relatório acadêmico com capturas completas não é publicado por privacidade. As referências históricas abaixo não substituem o registro vigente.
<!-- /STARUP-PARTE-2-2026-12-02 -->

**Grandes ideias, grandes resultados.**

Faculdade Senac Pernambuco · Análise e Desenvolvimento de Sistemas · 5º período · Turma 39 · 2026.2 · Recife/PE

Desenvolvemos a StarUP para conectar startups em validação, contratantes PF/PJ e investidores, com um fluxo de demandas, propostas, entregas, avaliações e descoberta por compatibilidade. Este repositório reúne a documentação de negócio e engenharia, os resultados técnicos, a governança e a matriz de avaliação acadêmica.

## Visão da entrega

| Indicador | Registro |
|---|---:|
| Módulos documentais | 17 |
| Entregáveis catalogados | 521 |
| Registros históricos de metadados | 175 |
| Testes automatizados locais aprovados | 302/302 |
| Backend | 257/257 |
| Frontend | 45/45 |

A aprovação dos 302 testes foi observada na execução local de 01/12/2026, com PostgreSQL. Ela não equivale a homologação externa, cobertura de código de 100% ou aceite formal. O relatório de resultados vigentes prevalece sobre estados históricos encontrados nos módulos.

## Índice mestre

| Seção | Conteúdo |
|---|---|
| 1 | [Síntese executiva e resultados vigentes](evidencias-publicas/README.md) |
| 2 | [Matriz de avaliação dos professores e roteiro de defesa](academico/avaliacao.md) |
| 3 | [Plano de negócio, pesquisa e validação](academico/plano-negocio.md) |
| 4 | [17 módulos especializados](#módulos-especializados) |
| 5 | [Diagramas e modelos](diagramas/README.md) · [Complementos técnicos](diagramas/complementos.md) |
| 6 | [Rastreabilidade e catálogo de 521 entregáveis](rastreabilidade/README.md) |
| 7 | [Metadados e inventário](metadados/README.md) |
| 8 | [Encerramento, aceite e referências](academico/encerramento.md) |

## Módulos especializados

| Módulo | Tema |
|---|---|
| 00 | [Governança documental](docs/00-governanca-documental/README.md) |
| 01 | [Visão e estratégia de negócio](docs/01-visao-estrategia-negocio/README.md) |
| 02 | [Gestão do projeto](docs/02-gestao-projeto/README.md) |
| 03 | [Engenharia de requisitos](docs/03-engenharia-requisitos/README.md) |
| 04 | [Processos de negócio](docs/04-processos-negocio/README.md) |
| 05 | [UX/UI e acessibilidade](docs/05-ux-ui-acessibilidade/README.md) |
| 06 | [Modelagem de software](docs/06-modelagem-software/README.md) |
| 07 | [Arquitetura de software](docs/07-arquitetura-software/README.md) |
| 08 | [Banco de dados e engenharia de dados](docs/08-banco-engenharia-dados/README.md) |
| 09 | [Frontend, backend, APIs e integrações](docs/09-fullstack-apis-integracoes/README.md) |
| 10 | [Segurança, privacidade e LGPD](docs/10-seguranca-privacidade-lgpd/README.md) |
| 11 | [Qualidade, testes, validação e homologação](docs/11-testes-validacao-homologacao/README.md) |
| 12 | [DevOps, infraestrutura e configurações](docs/12-devops-infraestrutura/README.md) |
| 13 | [Operação, suporte e manutenção](docs/13-operacao-manutencao/README.md) |
| 14 | [Gestão do produto e evolução](docs/14-gestao-produto-evolucao/README.md) |
| 15 | [Manuais, entrega e documentação acadêmica](docs/15-documentacao-academica/README.md) |
| 16 | [Equipe de desenvolvimento e GitHub](docs/16-equipe-github/README.md) |

## Equipe

| Integrante | Função | GitHub |
|---|---|---|
| João Pedro | CTO / Líder Técnico | [santpedroj](https://github.com/santpedroj) |
| Luís Augusto | Desenvolvedor Backend | [luisign04](https://github.com/luisign04) |
| Victor Torres | Desenvolvedor Frontend | [victorres-syst](https://github.com/victorres-syst) |
| Marlio Ramos | Líder de Documentação | [marlioramos](https://github.com/marlioramos) |
| Giseli Felix | Apresentação, Apoio Geral, Figma e Documentação | [giseli25](https://github.com/giseli25) |
| Guilherme Ramos | Líder de UX/UI e Desenvolvedor Backend | [GuilhermeHRL](https://github.com/GuilhermeHRL) |

## Repositórios e aplicação

- [Frontend](https://github.com/starup-pi/starup-frontend)
- [Backend](https://github.com/starup-pi/starup-backend)
- [Documentação](https://github.com/starup-pi/starup-documentation)
- [Aplicação StarUP](https://staruppi.vercel.app/)

## Controle documental e integridade

- ID: `STARUP-PI-DOC-2.0` · Versão: `2.0` · Consolidação: `02/12/2026`.
- [Metadados do projeto em JSON](metadados/projeto.json) · [Catálogo histórico em CSV](metadados/catalogo-historico.csv) · [Catálogo histórico em JSON](metadados/catalogo-historico.json).
- [Manifesto SHA-256 do conteúdo desta distribuição](metadados/manifesto-sha256.csv) · [Histórico de alterações](CHANGELOG.md).
- Os hashes de origem identificam arquivos históricos; o manifesto atual identifica os arquivos efetivamente distribuídos nesta publicação. A indexação não comprova suficiência ou homologação individual.

## Escopo e publicação

O repositório contém documentação modular em Markdown UTF-8, YAML, tabelas, Mermaid e anexos acadêmicos públicos (PDF, DOCX e slides), além de logs e recortes selecionados de testes. Dados privados, credenciais e capturas integrais identificáveis permanecem em arquivo acadêmico restrito. As referências históricas são mantidas para auditoria. O código alterado localmente não foi recebido para inspeção e não foi publicado por este pacote. Não presumimos aprovação dos docentes, conformidade certificada, nota máxima ou assinatura. O recebimento real de Web Push, reteste do ambiente publicado e aceite formal permanecem não comprovados nesta rodada.


## Verificação complementar — 02/12/2026

[Resultados e plano de fechamento](entrega-parte-2/qualidade/validacao-complementar/README.md): 30 testes de frontend histórico, 8 verificações isoladas de score/ranking e 10 testes isolados de contratação simulada aprovados; comparação de commits realizada; acesso publicado e regressão integrada bloqueados. Os 302 testes e 37 evidências de 01/12 permanecem como histórico separado.
