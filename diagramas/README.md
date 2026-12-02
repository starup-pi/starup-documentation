---
document_id: "DOC-PI-05-STARUP-F54AB6E7712E"
title: "5. Diagramas e modelos"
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

# 5. Diagramas e modelos

[← Índice mestre](../README.md) · [Resultados vigentes](../evidencias-publicas/README.md) · [Matriz acadêmica](../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

### Arquitetura

Modelo de referência da baseline.

```mermaid
flowchart TD
 U["Cliente, startup ou investidor"] --> P["PWA HTML/CSS/JavaScript"]
 P -->|"HTTP e sessão / CSRF"| D["Django e DRF"]
 D --> B["PostgreSQL"]
 D --> R["Redis"]
 D --> M["Storage de imagens"]
 D --> O["Outbox de push"]
 O --> W["Provedor Web Push"]
```

### Dados

Modelo de referência da baseline.

```mermaid
erDiagram
 USUARIO ||--o| CLIENT_PROFILE : possui
 USUARIO ||--o| STARTUP_PROFILE : possui
 USUARIO ||--o| INVESTOR_PROFILE : possui
 CLIENT_PROFILE ||--o{ DEMAND : publica
 CATEGORY ||--o{ DEMAND : classifica
 DEMAND ||--o{ DEMAND_IMAGE : possui
 DEMAND ||--o{ SOLUTION : recebe
 STARTUP_PROFILE ||--o{ SOLUTION : envia
 SOLUTION ||--o{ SOLUTION_STATUS_EVENT : registra
 SOLUTION ||--o| REVIEW : recebe
```

### Estados solucao

Modelo de referência da baseline.

```mermaid
stateDiagram-v2
 [*] --> SUBMITTED
 SUBMITTED --> ACCEPTED: cliente aceita
 SUBMITTED --> REJECTED: cliente rejeita ou aceita concorrente
 SUBMITTED --> WITHDRAWN: startup retira
 ACCEPTED --> IN_PROGRESS: startup inicia
 IN_PROGRESS --> DELIVERED: startup entrega
 DELIVERED --> COMPLETED: cliente avalia
 COMPLETED --> [*]
 REJECTED --> [*]
 WITHDRAWN --> [*]
```

### Sequencia aceite

Modelo de referência da baseline.

```mermaid
sequenceDiagram
 participant C as Cliente
 participant A as API Django
 participant S as Serviço de soluções
 participant B as PostgreSQL
 C->>A: Aceitar proposta com sessão e CSRF
 A->>S: Dados validados e ator identificado
 S->>B: Bloquear demanda e solução
 S->>S: Conferir proprietário e estado
 S->>B: Aceitar escolhida e rejeitar pendentes
 S->>B: Gravar histórico e confirmar transação
 S-->>A: Resultado da ação
 A-->>C: Resposta para atualizar interface
```

[Complementos de governança, produto, qualidade e operação](complementos.md)
