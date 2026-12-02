---
document_id: "DOC-PI-05-STARUP-8296A6474B96"
title: "TAM, SAM e SOM — StarUP 2.0"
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

# TAM, SAM e SOM — StarUP 2.0

[← Entrega Parte 2](../README.md) · [Canvas em PDF](../arquivos/StarUP_TAM_SAM_SOM.pdf)

Base de planejamento Sebrae, levantamento de 2025: 22.869 startups no Brasil e 1.188 em Pernambuco, conforme estudo da equipe. O cliente pagador é o contratante; a unidade de dimensionamento é a startup transacionando. Estimamos comissões brutas da plataforma, não o gasto total dos clientes ou o lucro.

**Comissão média anual projetada por startup** = 2 × R$ 7,99 + 2 × 30% × 6 × R$ 8,73 = **R$ 47,408**. Mantemos três decimais até a multiplicação final.

| Indicador | Base e filtros | Fórmula | Comissões anuais projetadas |
| --- | --- | --- | ---: |
| TAM | 22.869 startups brasileiras mapeadas, sem filtro de elegibilidade | 22.869 × 47,408 | R$ 1.084.173,55 |
| SAM | 1.188 em Pernambuco × 25% (hipótese) = 297 elegíveis | 297 × 47,408 | R$ 14.080,18 |
| SOM | Meta de 30 startups no primeiro ano (10,10% do SAM) | 30 × 47,408 | R$ 1.422,24 |

SOM: 60 pilotos × R$ 19,90 + 108 mensalidades × R$ 34,90 = **R$ 4.963,20** em pagamentos brutos. Comissões: 60 × R$ 7,99 + 108 × R$ 8,73 = R$ 1.422,24. Conversão esperada: 18 pilotos; 6 mensalidades por conversão. Aportes, publicidade, licenciamento e serviços extras excluídos.

Com a simulação de 2,99% sobre pagamento bruto e 6% sobre comissões, a contribuição anual projetada é R$ 1.188,51. Custo operacional anual: R$ 12.600; saldo projetado −R$ 11.411,49. A meta inicial não sustenta os custos. Não é receita realizada.

O TAM histórico filtrado de R$ 271.043,39 deixa de ser o indicador oficial para seguir a orientação do professor de utilizar o mercado total antes dos filtros. O valor histórico permanece nos documentos de procedência. A atualização não muda a versão oficial 2.0.
