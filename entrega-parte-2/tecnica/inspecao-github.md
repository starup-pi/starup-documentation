---
document_id: "DOC-PI-05-STARUP-854E60326405"
title: "Inspeção da versão publicada — 02/12/2026"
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

# Inspeção da versão publicada — 02/12/2026

[Índice técnico](README.md) · [Registro vigente](../atualizacao-vigente.md) · [Registro estruturado](../qualidade/validacao-complementar/inspecao-main-02-12.json)

| Repositório | Commit da main | Arquivos | Resultado |
|---|---|---:|---|
| [Documentação](https://github.com/starup-pi/starup-documentation/tree/26468ffbb704e8eaa751b3a26ea7ccd17455fcca) | `26468ff` | 47 | 17 módulos e equipe; pacote novo não publicado |
| [Backend](https://github.com/starup-pi/starup-backend/tree/e2093451db2893da1ceda861584b6fdc2cd0f3b3) | `e209345` | 143 | Igual à baseline histórica |
| [Frontend](https://github.com/starup-pi/starup-frontend/tree/69bcf9498230057f317dd6ae0dd93ed4d704fed5) | `69bcf94` | 14 | PR #2: assinaturas e simulação |

- [Perfis](https://github.com/starup-pi/starup-backend/blob/e2093451db2893da1ceda861584b6fdc2cd0f3b3/src/starup_backend/profiles/models.py): StartupProfile possui nome, descrição, website e categoria; InvestorProfile possui alias. Estágio, localização, valor pretendido e tese/faixa de investimento não identificados nesses modelos.
- [Rotas](https://github.com/starup-pi/starup-backend/blob/e2093451db2893da1ceda861584b6fdc2cd0f3b3/config/urls.py): autenticação, demandas, propostas, avaliações, perfis, feed, push e rankings; não identificadas rotas financeiras ou de interesse/conexão bilateral.
- [Algoritmo](https://github.com/starup-pi/starup-backend/blob/e2093451db2893da1ceda861584b6fdc2cd0f3b3/src/starup_backend/matchmaking.py): score determinístico, não inferência de modelo treinado.
- [PR #2](https://github.com/starup-pi/starup-frontend/pull/2) e [app.js](https://github.com/starup-pi/starup-frontend/blob/69bcf9498230057f317dd6ae0dd93ed4d704fed5/app.js#L508-L551): preços, prévia de repasses, consentimento e confirmação de simulação; nenhuma API financeira ou persistência de contrato nessa funcionalidade.

## Contrato REST verificável

A [cópia exata do OpenAPI publicado](openapi-publicado.yaml) tem 32 operações em 28 caminhos; hash Git blob SHA-1 `7c8591ce0f4ad149f337501626f3bdd0d4b0db95`. A cópia original fornecida pela equipe tem o mesmo hash do arquivo consultado no GitHub. A [baseline documental](openapi-baseline.yaml) é preservada. Os pares método/caminho são iguais, mas há diferenças de anotação de segurança nos dois GETs `/api/v1/demands/` e `/api/v1/demands/{id}/`: o contrato publicado declara `cookieAuth`; a baseline documental omite essa anotação; consultar [comparação estruturada](../qualidade/validacao-complementar/inspecao-main-02-12.json). O contrato publicado não foi regenerado a partir do deploy, e não certifica comportamento em produção.

## Parecer

O relato da equipe de implementação de ML e pagamentos permanece histórico. O código publicado confirma apenas matchmaking por regras e simulação. A versão local da equipe e o commit efetivamente implantado ainda precisam ser conciliados. A nova documentação não modifica o software nem presume nota ou homologação.
