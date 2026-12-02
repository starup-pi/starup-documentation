---
document_id: "DOC-PI-05-STARUP-308819F8C890"
title: "Relatório de regras de negócio e High Tech"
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
document_type: "ENTREGA"
source_scope: "Consolidação documental; evidências e limites no conteúdo"
---

# Relatório de regras de negócio e High Tech

[← Entrega Parte 2](../README.md)

> StarUP 2.0 • Consolidação documental: 02/12/2026. Documento de origem: `StarUP_Relatorio_Regras_de_Negocio_e_High_Tech_2.0.docx`. Os resultados de testes mantêm a data de execução original.

**Relatório da documentação — regras de negócios e tecnologias usadas no PI (High Tech)**

[PDF para entrega acadêmica](../arquivos/StarUP_Relatorio_Regras_de_Negocio_e_High_Tech_2.0.pdf) · [Arquivo Word editável](../arquivos/StarUP_Relatorio_Regras_de_Negocio_e_High_Tech_2.0.docx)

[Regras de negócio](../../docs/04-processos-negocio/README.md) · [Arquitetura](../../docs/07-arquitetura-software/README.md) · [APIs](../../docs/09-fullstack-apis-integracoes/README.md) · [Validação complementar de 02/12](../qualidade/validacao-complementar/README.md).

StarUP  /  2.0

GRANDES IDEIAS, GRANDES RESULTADOS.

Relatório de documentação: regras de negócio e tecnologias

Projeto Integrador • Parte 2 | High Tech

Faculdade Senac Pernambuco • Análise e Desenvolvimento de Sistemas • 5º período • Turma 39 • 2026.2

Versão 2.0 | Revisão: 02/12/2026 | Base documental e testes: 01/12/2026

### 01  Visão geral e objetivo

Desenvolvemos a StarUP como uma plataforma digital responsiva e instalável (PWA) para conectar startups em validação, contratantes pessoas físicas e jurídicas e investidores. Nosso objetivo é reduzir a dificuldade de encontrar soluções, permitir testes de baixo custo e construir evidências de entregas e avaliações que apoiem decisões comerciais e de investimento.

Este relatório consolida as regras que orientam o produto, a arquitetura tecnológica que as executa e os elementos High Tech que diferenciam a solução. Utilizamos a documentação publicada no GitHub e as atualizações de implementação informadas pela equipe.

| Público | Valor entregue |
| --- | --- |
| Startups | Acesso a demandas, propostas, testes com clientes, avaliações e histórico para ampliar a credibilidade. |
| Contratantes PF/PJ | Descoberta de soluções, comparação de propostas, acompanhamento e avaliação das entregas. |
| Investidores | Consulta de resultados, perfis públicos e rankings, preservando a privacidade de sua identidade perante os demais participantes. |

### Equipe de desenvolvimento

João Pedro — CTO / Líder Técnico; Luís Augusto — Desenvolvedor Backend; Victor Torres — Desenvolvedor Frontend; Guilherme Ramos — Líder de UX/UI e Desenvolvedor Backend; Marlio Ramos — Líder de Documentação; Giseli Felix — Apresentação, Apoio Geral, Figma e Documentação.

| Documentação publicada<br>17 módulos especializados • 521 entregáveis catalogados • 302 testes automatizados locais aprovados. A catalogação não equivale à aprovação individual de todos os requisitos. |
| --- |

02 / NEGÓCIO

## Regras de negócio e fluxo operacional

Da identificação da necessidade à validação da solução.

| ID / Regra | Aplicação na StarUP |
| --- | --- |
| RN-001 • Perfis | Cadastro e permissões por papel: contratante, startup e investidor. O tipo de usuário não é alterado pela API de referência. |
| RN-002 • Propostas | Uma proposta por par startup/demanda, respeitando o estado da demanda. |
| RN-003 • Aceite | O proprietário seleciona uma proposta. O aceite é transacional e rejeita as demais propostas pendentes. |
| RN-004 • Entrega e avaliação | A startup selecionada inicia e registra a entrega. Somente o proprietário avalia após a entrega, uma vez, com nota inteira de 1 a 5. |
| RN-005 • Investidor | Consulta informações permitidas, sem publicar demandas, propostas ou avaliações no fluxo de referência. |
| RN-006 • Privacidade | Propostas e entregas não são públicas por padrão; acesso conforme autoria, participação e visibilidade. |
| RN-007 • Visibilidade | A demanda deve estar pública e aberta para receber propostas. O cliente controla a visibilidade; edição e cancelamento respeitam o estado. |

### Jornada e estados

| Fluxo de validação<br>Cadastro e perfil → busca/vitrine → demanda pública → recomendação → proposta → aceite → execução → entrega → avaliação → conclusão. |
| --- |

Na implementação de referência, a demanda passa a IN_PROGRESS no aceite; a proposta passa a IN_PROGRESS quando a startup inicia. Após DELIVERED, a avaliação válida conclui o fluxo. O ranking e a vitrine apoiam a descoberta; conexão bilateral com investidores exige comprovação específica.

### Integridade da operação

Validamos autoria, permissões, duplicidade e transições no servidor. O banco reforça unicidade de propostas, exclusividade de seleção e faixa de notas. Assim, ocultar botões na interface não é a única proteção das regras de negócio.

03 / MONETIZAÇÃO

## Regras comerciais e sustentabilidade

Modelo híbrido: marketplace, pagamento por teste e continuidade opcional.

| Modalidade | Valor pago | StarUP | Startup |
| --- | --- | --- | --- |
| Cadastro e acesso básico | Gratuito | — | — |
| Teste de 30 a 45 dias | R$ 19,90 | R$ 7,99 | R$ 11,91 |
| Continuidade mensal | R$ 34,90 | R$ 8,73 (25%*) | R$ 26,17 |
| Aporte negociado (proposta) | Valor acordado | 50% | 50% |

* Comissão de 25% sobre R$ 34,90 = R$ 8,725; arredondada para R$ 8,73, com saldo de R$ 26,17. Valores brutos antes de taxas e tributos.

### Condições de contratação

O teste tem preço único pelo período acordado e entrega delimitada. A continuidade depende da aprovação e autorização do contratante; não há renovação automática do teste. O acesso básico não exige mensalidade da startup. A divisão proposta do aporte exige acordo prévio e avaliação jurídica; não define participação societária nem garante investimento.

A main do frontend oferece simulação de contratação (PR #2, 01/12), sem API financeira, cobrança ou contrato persistido. A integração real informada pela equipe não foi identificada no backend publicado. A homologação requer evidência de gateway, transações e repasses.

### Dimensionamento e estratégia de mercado

| Indicador | Premissa | Receita bruta anual projetada |
| --- | --- | --- |
| TAM | 22.869 startups × R$ 47,408 | R$ 1.084.173,55 |
| SAM | 1.188 × 25% × R$ 47,408 | R$ 14.080,18 |
| SOM | 30 startups × R$ 47,408 | R$ 1.422,24 |

A receita média anual estimada por startup é 2 × R$ 7,99 + 2 × 30% × 6 × R$ 8,73 = R$ 47,408. Base de mercado: Sebrae, levantamento de 2025, conforme estudo da equipe. O TAM é nacional; o SAM aplica recorte pernambucano e elegibilidade; o SOM representa a meta inicial. Não são receitas realizadas.

Com custo operacional estimado de R$ 1.050/mês (R$ 12.600/ano), o SOM inicial não cobre os gastos projetados. Priorizamos aquisição em Recife e Pernambuco, prospecção direta e validação de conversão, retenção e custo de aquisição antes da expansão ao Nordeste.

04 / TECNOLOGIA

## Arquitetura Full Stack e tecnologias

Uma arquitetura cliente-servidor com responsabilidades separadas.

| Camada | Tecnologia | Finalidade |
| --- | --- | --- |
| Interface | HTML, CSS, JavaScript | PWA responsiva, formulários, estados, navegação e consumo da API. |
| Servidor | Python / Django / DRF | API REST, regras de negócio, autorização, serviços e validação de dados. |
| Persistência | PostgreSQL / ORM | Dados relacionais, restrições, transações e migrações. |
| Apoio | Redis / storage Django | Cache e limites conforme configuração; armazenamento de imagens. |
| PWA | Manifest, Service Worker, Web Push | Instalação, cache público offline e notificações autorizadas. |
| Nuvem | Vercel / Render | Hospedagem do frontend e backend; integração HTTPS. |
| Engenharia | Git/GitHub, OpenAPI, pytest, Node.js, Ruff, Black | Versionamento, contrato, testes e padronização de código. |

### Arquitetura de comunicação

| Fluxo técnico<br>Navegador / PWA → HTTPS e API REST → views e serializers → services e selectors → ORM → PostgreSQL. Redis, storage e fila de notificações apoiam o processamento conforme configuração. |
| --- |

### APIs e dados

Exemplos do contrato de referência: GET /api/v1/feed/; GET /api/v1/matchmaking/recommended-demands/; POST /api/v1/demands/; POST /api/v1/solutions/; POST /api/v1/solutions/{id}/transition/; POST /api/v1/reviews/. O contrato OpenAPI detalha campos, métodos e respostas.

O modelo relacional reúne usuários, perfis, categorias, demandas, soluções, eventos de status, avaliações, consentimento e registros de notificações. Chaves primárias e estrangeiras, restrições únicas e transações preservam a consistência dos dados.

05 / HIGH TECH

## Tecnologias avançadas e diferencial

A tecnologia atua sobre um problema concreto: descobrir oportunidades e validar soluções com menor atrito.

### Matchmaking inteligente e Machine Learning

O matchmaking organiza recomendações e rankings com base em critérios de compatibilidade e histórico, como setor, avaliações e entregas. A versão de referência publicada usa regras explicáveis de pontuação. Isso facilita a seleção de startups para demandas e a consulta de resultados pelos investidores.

O score publicado é determinístico: 25% setor, 35% avaliações, 25% experiência por entregas e 15% maturidade. A equipe relatou ML implementado; não identificamos treinamento, artefato de modelo ou inferência treinada na main. Não atribuímos precisão ou ganhos sem evidências.

| Componente High Tech | Valor para o negócio |
| --- | --- |
| Recomendação e ranking | Reduzir tempo de descoberta e priorizar oportunidades relevantes. |
| Machine Learning | Evolução informada pela equipe, não comprovada no código publicado; baseline por regras. |
| PWA e nuvem | Facilitar acesso em múltiplos dispositivos e evolução do produto sem instalação tradicional. |
| Automação de processos | Aplicar regras de transição, impedir duplicidades e preservar histórico. |
| Integração financeira | Simulação pública de contratação; gateway e repasses reais não identificados. |
| Engenharia de dados | Consolidar registros de entregas e avaliações para apoiar indicadores e decisões. |

### Governança, segurança e responsabilidade

Utilizamos autenticação por sessão, proteção CSRF, permissões por papel e participação, validação de dados e separação de informações públicas e privadas. A documentação de referência registra Argon2, consentimento, política de privacidade e exclusão de conta. A identidade reservada do investidor não equivale à anonimização irreversível.

O uso de dados em recomendações exige minimização, controle de acesso e avaliação de vieses. A adoção de Machine Learning não elimina a necessidade de critérios explicáveis, testes e supervisão. Não afirmamos certificação de conformidade integral com a LGPD.

06 / EVIDÊNCIAS

## Qualidade, rastreabilidade e entrega

Resultados da rodada local de 01/12/2026 e referências para conferência.

| Verificação | Resultado |
| --- | --- |
| Backend / pytest | 257 de 257 aprovados; 17,36 s. |
| Frontend / Node.js | 45 de 45 aprovados; 465,3193 ms. |
| Total local | 302 de 302 aprovados (100% dos casos executados). |
| Banco e contrato | PostgreSQL 17.12; migrações e validação OpenAPI superadas. |
| Qualidade | Ruff sem ocorrências; Black sem necessidade de reformatação. |
| Documentação | Pull Request nº 1 integrado à main; 17 módulos e 46 arquivos alterados. |

Os resultados locais não equivalem à cobertura de código de 100% ou ao aceite final. O fluxo principal possui evidências históricas de produção. A entrega real de Web Push, a nova restauração de backup, a validação específica de ML e pagamentos, os testes com usuários externos e a conexão bilateral com investidores requerem evidências adicionais. A inspeção de 02/12 confirma a simulação de assinaturas e o ranking determinístico; o código publicado não demonstra ML treinado nem gateway de pagamentos.

### Links para entrega e rastreabilidade

Documentação do PI (índice mestre) — https://github.com/starup-pi/starup-documentation

Requisitos e regras — https://github.com/starup-pi/starup-documentation/tree/main/docs/03-engenharia-requisitos

Processos de negócio — https://github.com/starup-pi/starup-documentation/tree/main/docs/04-processos-negocio

Arquitetura — https://github.com/starup-pi/starup-documentation/tree/main/docs/07-arquitetura-software

Banco de dados — https://github.com/starup-pi/starup-documentation/tree/main/docs/08-banco-engenharia-dados

APIs e integrações — https://github.com/starup-pi/starup-documentation/tree/main/docs/09-fullstack-apis-integracoes

Segurança e LGPD — https://github.com/starup-pi/starup-documentation/tree/main/docs/10-seguranca-privacidade-lgpd

Resultados vigentes — https://github.com/starup-pi/starup-documentation/tree/main/evidencias-publicas

Frontend — https://github.com/starup-pi/starup-frontend

Backend — https://github.com/starup-pi/starup-backend

Aplicação — https://staruppi.vercel.app/

### Conclusão

Integramos regras de negócio, desenvolvimento Full Stack e tecnologias de recomendação para criar uma plataforma de validação de startups. A evolução High Tech depende da comprovação de desempenho das recomendações, da integração financeira e da sustentabilidade comercial. A documentação modular permite acompanhar essa evolução e demonstrar as decisões de engenharia.
