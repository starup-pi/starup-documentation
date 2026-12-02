---
document_id: "DOC-PI-05-STARUP-FAD24A24BF7C"
title: "Avaliação e entrega acadêmica"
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

# Avaliação e entrega acadêmica

[← Entrega Parte 2](../README.md)

Prazo: 03/12/2026 às 23h59. Um integrante realiza o envio no Teams. Slides opcionais, caso usados.

| Critério | Peso | Referência e situação |
| --- | ---: | --- |
| Cadastros, autenticação e perfis | 5% | [Regras](../tecnica/regras-de-negocio-e-high-tech.md); cadastro e perfis testados; campos completos da rubrica não demonstrados. |
| Backend/API/banco | 10% | [Arquitetura, API, banco](../tecnica/README.md); regressão local aprovada; deploy atual não retestado. |
| PWA/frontend | 10% | [Arquitetura](../arquivos/Arquitetura_e_Full_Stack.pdf); JS puro, PWA e interface; admin SaaS e auditoria integral não comprovados. |
| Busca/filtros | 5% | [Matchmaking](../arquivos/Matchmaking_e_Validacao.pdf); filtros de tese/estágio/localização/faixa não demonstrados integralmente. |
| Matchmaking/interesses/conexões | 25% | Score e ranking de demanda/tração; ML informado implementado. Match bilateral de investimento e acompanhamento não comprovados. |
| Dashboard/indicadores/relatórios | 10% | Django Admin e indicadores registrados; dashboard global exigido não comprovado. |
| Canvas/plano/monetização | 10% | [Negócio](../README.md); todos os artefatos documentais organizados; viabilidade é hipótese. |
| Governança/LGPD | 10% | [Segurança](../arquivos/Governanca_LGPD_e_Seguranca.pdf); políticas e controles; conformidade formal não comprovada. |
| Verificação/validação | 10% | [Relatório](../qualidade/relatorio-de-execucao-dos-testes.md); 302 casos locais; beta testers e homologação externa ainda não comprovados. |
| Cloud/deploy/integração | 5% | [Repositórios e links](../README.md); PR documental integrado; nova validação de deploy e banco em nuvem não comprovada. |
| **Total** | **100%** | Todos os critérios mapeados, não uma nota atribuída. |

- [Matriz detalhada em PDF](../arquivos/Matriz_de_Aderencia_Rubrica.pdf)
- [Roteiro e checklist de entrega](../arquivos/Roteiro_Demonstracao_e_Checklist.pdf)
- [Slides em PDF](../arquivos/Slides_Apresentacao.pdf) · [PowerPoint](../arquivos/Slides_Apresentacao.pptx) — material de apoio da entrega, atualizar verbalmente pelo registro vigente se necessário.
- [Matriz acadêmica histórica](../../academico/avaliacao.md)

## Rastreabilidade completa

[60 requisitos individuais, critérios de aceitação e evidências](../docs-as-code/matriz-da-rubrica.md) · [CSV](../docs-as-code/rastreabilidade.csv) · [Casos planejados](../docs-as-code/casos-de-teste.md).
