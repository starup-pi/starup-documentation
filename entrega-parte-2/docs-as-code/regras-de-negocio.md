---
document_id: "DOC-PI-05-STARUP-1F454CAF17DE"
title: "Catálogo de regras de negócio"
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

# Catálogo de regras de negócio

[← Especificação](README.md) · [Processos](../../docs/04-processos-negocio/README.md) · [Requisitos originais](../../docs/03-engenharia-requisitos/README.md) · [Monetização](../negocio/modelo-de-monetizacao.md)

Mantemos os IDs RN-001 a RN-007 da baseline técnica. RN-COM é um namespace complementar, sem substituir a numeração comercial histórica RN-01 a RN-08. Regras comerciais são definidas; simulação de contratação publicada; pagamentos reais informados, não identificados na main; sem homologação específica.

| ID | Regra | Origem | Caso de referência | Requisito da rubrica |
| --- | --- | --- | --- | --- |
| RN-001 | Papel imutável pela API de referência | RF-001 | CT-01 | RUB-01-02 |
| RN-002 | Uma proposta por startup/demanda pública e aberta | RF-003 | CT-03 | RUB-02-03 |
| RN-003 | Aceite exclusivo e transacional; rejeitar demais pendentes | RF-004 | CT-03 | RUB-02-03 |
| RN-004 | Avaliação única inteira 1–5 pelo proprietário após entrega | RF-006 | CT-02 | RUB-09-02 |
| RN-005 | Investidor não escreve demanda, proposta ou avaliação na baseline | RF-007 | CT-04 | RUB-08-01 |
| RN-006 | Visibilidade e acesso conforme autoria e participação | RF-007 | CT-04 | RUB-08-02 |
| RN-007 | Demanda pública e OPEN pode receber proposta; cancelamento e edição por estado | RF-002 | CT-02 | RUB-09-02 |
| RN-COM-01 | Acesso básico gratuito aos três papéis | DOC-MONET | CT-PAY-01 | RUB-07-05 |
| RN-COM-02 | Piloto R$ 19,90, 30–45 dias; R$ 7,99 StarUP e R$ 11,91 startup | DOC-MONET | CT-PAY-01 | RUB-07-05 |
| RN-COM-03 | Continuidade opcional R$ 34,90; 25% arredondados a R$ 8,73; saldo R$ 26,17 | DOC-MONET | CT-PAY-02 | RUB-07-05 |
| RN-COM-04 | Continuidade só após autorização expressa; sem renovação automática do piloto | DOC-MONET | CT-PAY-02 | RUB-07-05 |
| RN-COM-05 | Divisão proposta de aporte 50/50; acordo prévio e revisão jurídica; não equity | DOC-MONET | CT-PAY-03 | RUB-07-05 |
