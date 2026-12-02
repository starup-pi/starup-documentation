---
document_id: "DOC-PI-05-STARUP-0DAD6BBE5FD7"
title: "Padrão Docs-as-Code e governança documental"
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

# Padrão Docs-as-Code e governança documental

[← Especificação](README.md)

## Metadados obrigatórios

Todo Markdown versionado nesta atualização recebe YAML frontmatter com `document_id`, `title`, `version`, `status`, `created_at`, `updated_at`, `authors`, `domain`, `tech_stack`, `compliance_standards`. Campos adicionais: `project_id`, `product_version`, `document_type`, `source_scope`. O master recebe `DOC-PI-05-STARUP-001`; demais IDs são derivados do caminho por hash estável e validados quanto à unicidade. Datas do frontmatter referem-se à criação/normalização dos metadados nesta revisão, não às datas históricas de execução; estas ficam no corpo original. Versão do produto 2.0; versão documental 2.0.0; status Em revisão. Referências normativas são orientadoras, não certificação.

## Taxonomia e estados

| Namespace | Finalidade |
| --- | --- |
| DOC-PI-05-STARUP-* | Identificação de arquivos Markdown |
| DOC-LEAN / DOC-BMC etc. | Apelidos estáveis dos artefatos para rastreabilidade |
| RF / RNF / RN-001... | Catálogos históricos preservados |
| RN-COM-* | Regras comerciais vigentes |
| CR-01..10 | Critérios e pesos da rubrica |
| RUB-CC-II | Exigência individual (critério e item) |
| CT-RUB-CC-II | Caso planejado para uma exigência |
| CT-ML, CT-PAY etc. | Validação complementar |
| EV-01..37 | Referências às evidências do relatório |
| API-001..032 | Operações do contrato OpenAPI baseline |

Estados de atendimento: `ATENDIDO_DOCUMENTAL`, `PARCIAL`, `NAO_COMPROVADO`. Estados de execução: `PLANEJADO` para novos casos, resultados históricos/locais descritos no relatório. Estado documental Em revisão não significa aprovação acadêmica. Não confundir cobertura de mapeamento com percentual de nota.

## Rastreabilidade e controle de mudança

Rubrica → requisito individual → critério de aceitação → caso planejado → referência de evidência/documento → módulo de origem. O índice JSON resolve referências; o CSV serve para revisão humana. Alterar conteúdo no Markdown, manter ID e histórico, atualizar data e vínculos, revisar o diff, validar links novos e manifesto, abrir PR. Arquivos binários são anexos, não recebem frontmatter; são registrados no inventário e manifesto. Não publicar logs com segredos, dados pessoais ou capturas integrais; originais acadêmicos permanecem fora do repo.

## Validação automatizada

Executar o validador `entrega-parte-2/docs-as-code/validar_documentacao.py` no repositório (Python 3.10+; biblioteca padrão). Verifica metadados, IDs, pesos, 60 requisitos, casos, 32 operações, referências, links relativos dos documentos novos e manifesto SHA-256 dos blobs staged ou HEAD. Os links históricos de origem que representam material sob guarda da equipe não são recriados artificialmente. A validação documental não faz chamadas de produção ou executa testes do software. Em novo PR, revisar os artefatos PDF/Word e a privacidade antes de integrar.
