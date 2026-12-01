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
