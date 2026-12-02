---
document_id: "DOC-PI-05-STARUP-08B31F34E0BF"
title: "Catálogo de operações da API REST"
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

# Catálogo de operações da API REST

[← Especificação](README.md) · [Contrato OpenAPI](../tecnica/openapi-baseline.yaml) · [CSV](api-catalogo.csv) · [Módulo 09](../../docs/09-fullstack-apis-integracoes/README.md)

32 operações extraídas do contrato histórico, não do deploy atual. A anotação de segurança da baseline pode divergir das rotas públicas efetivas; confirmar antes de consumir. Não inventamos endpoints de ML, pagamentos ou conexões de investidores.

| ID | Método | Rota | operationId | Respostas declaradas |
| --- | --- | --- | --- | --- |
| API-001 | GET | `/api/v1/auth/csrf/` | `auth_csrf_retrieve` | 200 |
| API-002 | POST | `/api/v1/auth/login/` | `auth_login_create` | 200 |
| API-003 | POST | `/api/v1/auth/logout/` | `auth_logout_create` | 204 |
| API-004 | POST | `/api/v1/auth/register/` | `auth_register_create` | 202 |
| API-005 | GET | `/api/v1/categories/` | `categories_list` | 200 |
| API-006 | GET | `/api/v1/clients/{id}/` | `clients_retrieve` | 200 |
| API-007 | GET | `/api/v1/clients/{id}/demands/` | `clients_demands_list` | 200 |
| API-008 | GET | `/api/v1/demand-images/{image_id}/` | `demand_images_retrieve` | 200 |
| API-009 | GET | `/api/v1/demands/` | `demands_list` | 200 |
| API-010 | POST | `/api/v1/demands/` | `demands_create` | 201 |
| API-011 | GET | `/api/v1/demands/{id}/` | `demands_retrieve` | 200 |
| API-012 | PATCH | `/api/v1/demands/{id}/` | `demands_partial_update` | 200 |
| API-013 | POST | `/api/v1/demands/{id}/cancel/` | `demands_cancel_create` | 200 |
| API-014 | GET | `/api/v1/feed/` | `feed_list` | 200 |
| API-015 | GET | `/api/v1/matchmaking/demands/{demand_id}/` | `matchmaking_demands_list` | 200 |
| API-016 | GET | `/api/v1/matchmaking/recommended-demands/` | `matchmaking_recommended_demands_list` | 200 |
| API-017 | GET | `/api/v1/matchmaking/traction-showcase/` | `matchmaking_traction_showcase_list` | 200 |
| API-018 | GET | `/api/v1/me/` | `me_retrieve` | 200 |
| API-019 | DELETE | `/api/v1/me/` | `me_destroy` | 204 |
| API-020 | PATCH | `/api/v1/my-startups/{id}/` | `my_startups_partial_update` | 204 |
| API-021 | GET | `/api/v1/push/config/` | `push_config_retrieve` | 200 |
| API-022 | POST | `/api/v1/push/subscriptions/` | `push_subscriptions_create` | 201 |
| API-023 | DELETE | `/api/v1/push/subscriptions/{subscription_id}/` | `push_subscriptions_destroy` | 204 |
| API-024 | POST | `/api/v1/reviews/` | `reviews_create` | 201 |
| API-025 | GET | `/api/v1/solutions/` | `solutions_list` | 200 |
| API-026 | POST | `/api/v1/solutions/` | `solutions_create` | 201 |
| API-027 | GET | `/api/v1/solutions/{id}/` | `solutions_retrieve` | 200 |
| API-028 | GET | `/api/v1/solutions/{id}/history/` | `solutions_history_list` | 200 |
| API-029 | POST | `/api/v1/solutions/{id}/transition/` | `solutions_transition_create` | 200 |
| API-030 | GET | `/api/v1/startups/` | `startups_list` | 200 |
| API-031 | GET | `/api/v1/startups/{id}/` | `startups_retrieve` | 200 |
| API-032 | GET | `/api/v1/startups/{id}/demands/` | `startups_demands_list` | 200 |

## Conferência da main

Os 32 pares método/caminho coincidem com o [OpenAPI publicado](../tecnica/openapi-publicado.yaml). Duas rotas de demandas têm diferenças de contrato; [inspeção](../tecnica/inspecao-github.md). Este catálogo preserva a referência histórica; use a cópia publicada para detalhes do commit remoto.
