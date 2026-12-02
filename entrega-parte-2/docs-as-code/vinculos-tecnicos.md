---
document_id: "DOC-PI-05-STARUP-799F09884031"
title: "Vínculos técnicos ponta a ponta"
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

# Vínculos técnicos ponta a ponta

[← Matriz](matriz-da-rubrica.md) · [API](api-catalogo.md) · [Regras](regras-de-negocio.md) · [CSV completo](rastreabilidade.csv)

Vínculos descrevem apenas os componentes da baseline relacionados ao requisito, não sua homologação integral. Onde não há rota ou regra demonstrada, o campo permanece vazio. IDs de API não são endpoints de ML/pagamento/investimento inventados.

| Requisito | API(s) de referência | Regras | Entidades / camada / limite |
| --- | --- | --- | --- |
| RUB-01-01 | API-001, API-002, API-003, API-004, API-018 | RN-001 | User e perfis |
| RUB-01-02 | API-018, API-020, API-031, API-006 | RN-001 | User, perfis Cliente/Startup/Investidor |
| RUB-01-03 | API-005, API-020 | RN-001 | Category e StartupProfile; campos de investimento não comprovados |
| RUB-01-04 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-01-05 | API-018, API-020, API-031, API-006, API-012 | RN-001 | User e perfis; Demand |
| RUB-02-01 | API-001, API-002, API-003, API-004, API-018, API-030, API-009, API-014, API-005, API-015, API-016, API-017 | — | User, Demand, StartupProfile |
| RUB-02-02 | API-010, API-012, API-015 | — | Camadas views, serializers, services e selectors |
| RUB-02-03 | API-010, API-012, API-013, API-026, API-025, API-027, API-029, API-028, API-024 | RN-002, RN-003, RN-004 | Demand, Solution, Review e eventos |
| RUB-02-04 | API-015, API-016, API-017, API-026, API-029 | RN-002, RN-003 | Demand, Solution; match bilateral não comprovado |
| RUB-02-05 | API-001, API-002, API-003, API-004, API-018, API-019, API-008, API-010, API-012, API-013, API-026, API-025, API-027, API-029, API-028, API-024 | RN-001, RN-006 | Sessão, permissão, User, Demand, Solution |
| RUB-03-01 | API-001, API-002, API-003, API-004, API-018, API-010, API-012, API-013, API-026, API-025, API-027, API-029, API-028, API-024 | — | Frontend e recursos de domínio |
| RUB-03-02 | API-030, API-009, API-014, API-005, API-010, API-012 | — | Navegação e consumo REST |
| RUB-03-03 | API-018, API-020, API-031, API-006, API-015, API-016, API-017 | RN-001, RN-005 | Perfis; admin SaaS não comprovado |
| RUB-03-04 | — | — | Estado em memória do JavaScript; hooks React não se aplicam |
| RUB-03-05 | API-001, API-002, API-003, API-004, API-018, API-030, API-009, API-014, API-005, API-015, API-016, API-017, API-010, API-012, API-013, API-026, API-025, API-027, API-029, API-028, API-024 | — | Integração API/UI |
| RUB-03-06 | — | — | Componentes UI e acessibilidade |
| RUB-04-01 | API-030, API-009, API-014, API-005, API-031 | RN-005, RN-006 | StartupProfile; busca de investidor não demonstrada |
| RUB-04-02 | API-030, API-009, API-014, API-005, API-015, API-016, API-017 | — | Category, Demand; filtros de investimento não demonstrados |
| RUB-04-03 | API-030, API-009, API-014, API-005, API-011, API-031 | RN-006 | Demand, FeedPost, StartupProfile |
| RUB-04-04 | API-030, API-009, API-014, API-005, API-010, API-012 | RN-007 | Demand, Category |
| RUB-05-01 | API-015, API-016, API-017 | — | Demand, StartupProfile, Review; tese/capital/estágio não comprovados |
| RUB-05-02 | API-015, API-016, API-017 | — | Demand, StartupProfile, Review, Solution |
| RUB-05-03 | API-015, API-016, API-017 | RN-002 | Demand, StartupProfile, Solution |
| RUB-05-04 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-05-05 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-05-06 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-05-07 | API-015, API-016, API-017, API-010, API-012, API-013, API-026, API-025, API-027, API-029, API-028, API-024 | RN-002, RN-003, RN-004 | Demand, Solution, Review; conexão bilateral não demonstrada |
| RUB-05-08 | API-015, API-016, API-017 | — | Entradas e resultados da fórmula baseline; modelo ML específico não auditado |
| RUB-06-01 | API-018, API-020, API-031, API-006, API-015, API-016, API-017 | — | Telas e vitrine por perfil; não dashboard integral |
| RUB-06-02 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-06-03 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-06-04 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-06-05 | — | — | Django Admin; não painel analítico comprovado |
| RUB-07-01 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-07-02 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-07-03 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-07-04 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-07-05 | — | RN-COM-01, RN-COM-02, RN-COM-03, RN-COM-04, RN-COM-05 | Receitas/repasse definidos; sem endpoints financeiros no contrato |
| RUB-07-06 | — | RN-COM-02, RN-COM-03 | Comissões e custos projetados |
| RUB-07-07 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-07-08 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-07-09 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-08-01 | API-001, API-002, API-003, API-004, API-018, API-019, API-008, API-010, API-012, API-013, API-026, API-025, API-027, API-029, API-028, API-024 | RN-001, RN-005, RN-006 | User e permissões por papel/titularidade |
| RUB-08-02 | API-001, API-002, API-003, API-004, API-018, API-019, API-008 | RN-006 | Sessão, CSRF e proteção de mídia |
| RUB-08-03 | API-001, API-002, API-003, API-004, API-018, API-021, API-022, API-023 | — | Consentimento, inscrição Push e versão da política |
| RUB-08-04 | API-019, API-018, API-008 | RN-006 | User, exclusão e sanitização |
| RUB-08-05 | API-028, API-029 | RN-003, RN-004 | Eventos de status; auditoria integral não comprovada |
| RUB-08-06 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-09-01 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-09-02 | API-001, API-002, API-003, API-004, API-018, API-010, API-012, API-013, API-026, API-025, API-027, API-029, API-028, API-024, API-015, API-016, API-017 | RN-002, RN-003, RN-004 | Regras e API de referência |
| RUB-09-03 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-09-04 | API-001, API-002, API-003, API-004, API-018, API-030, API-009, API-014, API-005, API-015, API-016, API-017, API-010, API-012, API-013, API-026, API-025, API-027, API-029, API-028, API-024 | RN-002, RN-003 | Fluxo de demanda; conexão bilateral não comprovada |
| RUB-09-05 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-09-06 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-09-07 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-10-01 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-10-02 | API-001, API-002, API-003, API-004, API-018, API-010, API-012, API-013, API-026, API-025, API-027, API-029, API-028, API-024, API-015, API-016, API-017 | RN-002, RN-003, RN-004 | Integração local/histórica; reteste PROD necessário |
| RUB-10-03 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-10-04 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
| RUB-10-05 | — | — | Sem operação/entidade específica comprovada, ou requisito documental/organizacional. |
