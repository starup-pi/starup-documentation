---
document_id: "DOC-PI-05-STARUP-423A17A593F0"
title: "Relatório consolidado de Verificação e Validação"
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

# Relatório consolidado de Verificação e Validação

[Relatório detalhado](relatorio-de-execucao-dos-testes.md) · [37 evidências indexadas](indice-de-evidencias.md) · [Validação complementar](validacao-complementar/README.md) · [PDF](../arquivos/StarUP_Relatorio_Verificacao_Validacao_2.0.pdf)

| Rodada | Escopo | Resultado |
|---|---|---|
| 01/12/2026 | Backend pytest, PostgreSQL local 17.12 | 257/257, 17,36 s |
| 01/12/2026 | Frontend Node | 45/45, 465,3193 ms |
| 01/12/2026 | Total da rodada local | 302/302, zero falhas |
| 02/12/2026 | Frontend histórico | 30/30 (rodada separada) |
| 02/12/2026 | Score e ordenação isolados | 8/8 (rodada separada) |
| 02/12/2026 | Sondagem pública | Bloqueada por conectividade, sem status HTTP |
| 02/12/2026 | Backend integrado | Coleta bloqueada por dependências |
| 02/12/2026 | Inspeção da main | Backend histórico; frontend PR #2 simula contratação |

As 37 evidências incluem 33 históricas e 4 novas da rodada local de 01/12. O Word integral fica em uso acadêmico restrito; os recortes EV-34 e EV-35 estão na pasta pública. Não divulgar dados pessoais e credenciais. A [matriz dos 60 requisitos](../docs-as-code/matriz-da-rubrica.md) registra 31 atendidos documentalmente, 21 parciais e 8 sem comprovação suficiente; não é pontuação acadêmica. Os 60 casos de aceitação são planejados.

Escopo remanescente: campos de investimento, conexões bilaterais, dashboards, ML treinado, gateway financeiro, produção, acessibilidade, usabilidade com usuários reais, Web Push e backup atual. [Termo de homologação](termo-de-homologacao.md) não assinado. Não somamos reexecuções históricas aos 302 testes nem declaramos nova homologação.
