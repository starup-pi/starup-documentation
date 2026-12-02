---
document_id: "DOC-PI-05-STARUP-001"
title: "Especificação Técnica e Arquitetural - StarUP"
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
document_type: "ESPECIFICACAO"
source_scope: "Consolidação documental; evidências e limites no conteúdo"
---

# Especificação Técnica e Arquitetural - StarUP

**PI-05-STARUP · Produto 2.0 · Documento 2.0.0 · 02/12/2026 · Em revisão**

[← Índice da entrega](../README.md) · [Artefatos e links](artefatos.md) · [Matriz da rubrica](matriz-da-rubrica.md) · [Taxonomia e governança documental](padrao-documental.md)

## 1. Identificação e propósito

Faculdade Senac Pernambuco | ADS | 5º período | Turma 39 | 2026.2. Desenvolvemos uma plataforma SaaS/PWA que aproxima startups em validação, contratantes PF/PJ e investidores-anjo, reduzindo a dificuldade de encontrar primeiros clientes e reunir evidências de tração. O pagador é o contratante; o investidor consulta oportunidades permitidas. A equipe é João Pedro (CTO/líder técnico), Luís Augusto (backend), Victor Torres (frontend), Marlio Ramos (líder de documentação), Guilherme Ramos (líder de UX/UI e backend) e Giseli Felix (apresentação, apoio geral, Figma e documentação).

## 2. Escopo, requisitos e critérios de aceitação

O fluxo acadêmico requerido é cadastro → perfil → busca → recomendação/ranking → manifestação de interesse → match → conexão → acompanhamento. Na baseline identificamos cadastro e papéis CLIENT, STARTUP, INVESTOR; demanda pública → proposta → aceite exclusivo → execução → entrega → avaliação. A consulta de tração pelo investidor não comprova o fluxo bilateral de investimento. O Django Admin não equivale automaticamente a um dashboard SaaS. Preservamos essa diferença na [matriz individual dos 60 itens](matriz-da-rubrica.md), que cobre os dez critérios de peso total 100%, sem atribuição de nota.

- [Requisitos e regras da baseline](../../docs/03-engenharia-requisitos/README.md) · [Catálogo de regras](regras-de-negocio.md).
- [Processos de negócio](../../docs/04-processos-negocio/README.md) · [UX/UI](../../docs/05-ux-ui-acessibilidade/README.md).
- [Plano complementar de aceitação](casos-de-teste.md) · [Rastreabilidade CSV](rastreabilidade.csv) · [Requisitos JSON](requisitos-rubrica.json) · [Índice de referências JSON](referencias.json) · [Vínculos técnicos ponta a ponta](vinculos-tecnicos.md).

## 3. Arquitetura e stack

```mermaid
flowchart TD
    U[Contratante / Startup / Investidor] --> P[PWA HTML CSS JavaScript]
    P -->|HTTPS REST JSON| A[Django REST Framework]
    A --> V[Views e serializers]
    V --> S[Services e selectors]
    S --> B[(PostgreSQL)]
    S --> R[(Redis conforme configuração)]
    S --> N[Fila persistente Web Push]
    S --> M[Matching por regras da baseline]
    M -. evolução informada .-> L[Machine Learning]
    S -. integração informada .-> F[Pagamentos]
```

Frontend HTML/CSS/JS, PWA e service worker, estado em memória e roteamento hash; backend Python/Django/DRF, views, serializers, services, selectors, models e migrações; PostgreSQL persistente, Redis conforme configuração; sessão, CSRF e CORS. Vercel e Render são os endereços de deploy informados. API relativa exige mesma origem ou encaminhamento correto. Não inferimos microserviços, React hooks, fornecedor de pagamento ou arquitetura de ML não disponibilizados. Git/GitHub, pytest, Node.js, Ruff, Black e pip-audit suportam engenharia e qualidade.

[Arquitetura](../../docs/07-arquitetura-software/README.md) · [Diagramas](../../diagramas/README.md) · [DevOps](../../docs/12-devops-infraestrutura/README.md).

## 4. APIs e persistência

O [catálogo API](api-catalogo.md) extrai 32 operações do [OpenAPI 3.0.3 de referência](../tecnica/openapi-baseline.yaml). Endpoints de pagamentos, ML e interesse bilateral não são inventados. O modelo relacional possui usuário UUID, perfis, categoria, demanda, imagem, solução, evento, review, feed, consentimento e push; a unicidade de proposta, aceite e nota e as transações garantem integridade no escopo documentado. Consultar o [dicionário de dados e migrações](../../docs/08-banco-engenharia-dados/README.md) e [modelagem](../../docs/06-modelagem-software/README.md). Backup histórico restaurou 27 tabelas e uma imagem em ambiente isolado; restauração atual não comprovada.

## 5. High Tech, matchmaking e evolução

A fórmula documentada na baseline é S = 100 × (0,25C + 0,35M + 0,25E + 0,15T), limitada a 0–100 e arredondada a uma casa. C = 1 no setor compatível (0,2 caso contrário); M = média das notas/5 (0,5 sem notas); E = min(1; 0,4 + 0,2 × min(N;3)); T = 1 − exp(−0,5N), N = entregas concluídas. A vitrine geral usa C=1; score não é probabilidade de sucesso. O desempate considera score, nota, entregas, nome e UUID; recomendações excluem demandas já propostas. A inspeção de 02/12/2026 confirma ranking por regras e simulação de contratação. ML treinado e integração financeira real foram informados pela equipe, mas não identificados no código publicado; não homologados. A [validação complementar](../qualidade/plano-de-validacao-complementar.md) documenta o que precisa ser demonstrado.

[Relatório High Tech](../tecnica/regras-de-negocio-e-high-tech.md) · [Matching](../../docs/14-gestao-produto-evolucao/README.md) · [Status vigente](../atualizacao-vigente.md).

## 6. Negócio, mercado e monetização

- [Lean Canvas](../negocio/lean-canvas.md) e [Business Model Canvas](../negocio/business-model-canvas.md): nove blocos cada.
- [Canvas de Monetização](../negocio/canvas-de-monetizacao.md) e [estudo completo](../negocio/modelo-de-monetizacao.md): piloto R$ 19,90, comissão R$ 7,99, repasse R$ 11,91; continuidade opcional R$ 34,90, comissão 25% arredondada a R$ 8,73, repasse R$ 26,17. Proposta 50/50 de aporte sujeita a acordo e avaliação jurídica.
- [TAM/SAM/SOM](../negocio/tam-sam-som.md): R$ 1.084.173,55 / R$ 14.080,18 / R$ 1.422,24 anuais em comissões projetadas; 22.869 startups Brasil, 297 elegíveis em Pernambuco, meta 30 startups. Premissas de dois testes, 30% conversão e seis mensalidades.
- [Plano de negócio](../negocio/plano-de-negocio.md) · [Go-to-Market](../negocio/go-to-market.md): custo operacional estimado R$ 1.050/mês e orçamento de divulgação R$ 200/mês; meta inicial de 10 testes pagos em 20 pedidos; o SOM não cobre os custos. Valores não são faturamento realizado.

## 7. Governança, segurança, privacidade e LGPD

Sessão e CSRF em escritas, autorização por papel e titularidade no servidor, visibilidade controlada, consentimento, políticas versionadas, exclusão e sanitização, trilha de transições e proteção de arquivos. LGPD exige revisão de finalidades, bases legais, retenção, direitos, operadores e incidentes; não afirmamos conformidade certificada. [Governança e LGPD](../../docs/10-seguranca-privacidade-lgpd/README.md) · [Operação e manutenção](../../docs/13-operacao-manutencao/README.md).

## 8. Verificação, validação e evidências

Em 01/12/2026: 257/257 backend + 45/45 frontend = 302/302 testes locais, zero falhas, PostgreSQL 17.12, Python 3.12.15, Node 26.14.0; verificações de qualidade superadas conforme capturas. Não representa cobertura de código, homologação externa ou validação específica do ML/pagamentos. Há 37 registros de evidência (33 históricos e 4 da rodada recente); dois recortes públicos e Word integral restrito. A falha histórica de Web Push é preservada. Os 60 novos casos de aceitação são **planejados**, não executados adicionalmente. [Relatório de execução](../qualidade/relatorio-de-execucao-dos-testes.md) · [Índice de evidências](../qualidade/indice-de-evidencias.md) · [Módulo de qualidade](../../docs/11-testes-validacao-homologacao/README.md).

## 9. Cloud, entrega, operação e riscos

[Frontend](https://github.com/starup-pi/starup-frontend) · [Backend](https://github.com/starup-pi/starup-backend) · [PWA](https://staruppi.vercel.app/) · [API](https://starup-backend.onrender.com/) · [Documentação](https://github.com/starup-pi/starup-documentation). O PR nº 1 consolidou a documentação em 01/12; esta atualização depende de novo PR. Não retestamos o deploy, a instância de produção do banco, conexão bilateral, dashboard completo, beta testers, Web Push real ou restauração atual. Responsáveis devem anexar evidências sanitizadas e aprovar o aceite. [Roteiro e matriz acadêmica](../avaliacao/README.md).

## 10. Docs-as-Code e auditoria

O [padrão documental](padrao-documental.md) define frontmatter, IDs, taxonomias, estados, critérios de mudança e validações. O catálogo histórico de 521 entregáveis e 175 registros de metadados não foi renumerado. O manifesto SHA-256 é regenerado a partir de blobs staged; o pacote possui validador reproduzível e instruções de publicação. Referências IEEE 830, ISO/IEC 25010 e OpenAPI 3.0 orientam a organização; não constituem certificação ou declaração de conformidade integral. A baseline histórica permanece preservada.

## Revisão da main e complementos

[Inspeção técnica](../tecnica/inspecao-github.md) · [OpenAPI publicado](../tecnica/openapi-publicado.yaml) · [Matchmaking/ML](../tecnica/matchmaking-e-ml.md) · [Assinaturas/pagamentos](../tecnica/assinaturas-e-pagamentos.md) · [V&V](../qualidade/relatorio-verificacao-validacao.md).
