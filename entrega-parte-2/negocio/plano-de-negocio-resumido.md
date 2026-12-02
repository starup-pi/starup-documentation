---
document_id: "DOC-PI-05-STARUP-03354CBF1CA6"
title: "Plano de negócio — versão resumida"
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

# Plano de negócio — versão resumida

[← Entrega Parte 2](../README.md)

> StarUP 2.0 • Consolidação documental: 02/12/2026. Documento de origem: `StarUP_Plano_de_Negocio_2.0_Word.docx`. Os resultados de testes mantêm a data de execução original.

[Arquivo Word editável](../arquivos/StarUP_Plano_de_Negocio_2.0_Word.docx)

StarUP 2.0  /  Projeto Integrador – Parte 2

Plano de negócio

Modelo de negócio, proposta de valor, mercado e viabilidade | 01/12/2026

Faculdade Senac Pernambuco • ADS • 5º período • Turma 39 • 2026.2

Equipe: João Pedro Santana, Victor Torres, Luís Augusto, Marlio Ramos, Guilherme Ramos e Giseli Félix.

## 1. Resumo executivo

Desenvolvemos a StarUP como plataforma web instalável para conectar startups em validação, contratantes CPF/CNPJ e investidores. O contratante publica uma necessidade, recebe propostas, escolhe a solução, acompanha a execução e avalia a entrega. A startup constrói referências comerciais; o investidor consulta histórico público e ranking de tração sem expor seu perfil aos demais participantes.

Nosso mercado inicial é Recife e Pernambuco, com expansão planejada para o Nordeste. Adotamos um modelo SaaS/marketplace. A inspeção de 02/12/2026 confirma ranking por regras e simulação de contratação. ML treinado e integração financeira real foram informados pela equipe, mas não identificados no código publicado; não homologados.

## 2. Público-alvo e proposta de valor

| Público | Necessidade | Proposta de valor |
| --- | --- | --- |
| Startups em validação | Primeiros clientes, feedback e referências | Pilotos de escopo definido, propostas, entregas e avaliações. |
| Contratantes PF/PJ; foco pagador em empresas | Comparar soluções e reduzir risco | Demanda, ranking, teste acessível e continuidade opcional. |
| Investidores-anjo | Encontrar oportunidades com histórico | Consulta discreta de perfis e avaliações, sem auditoria ou aconselhamento. |

## 3. Problema e evidência

A pesquisa Customer Discovery e JTBD original utiliza fontes secundárias. Relatamos entrevistas com uma startup e um investidor, sem transcrições ou respostas primárias verificáveis. As personas Heitor, Fernanda e Felipe são instrumentos de projeto. A aceitação dos preços, o interesse em aportar e a retenção ainda precisam de validação comercial.

## 4. Posicionamento competitivo

| Alternativa | Tipo | Nosso posicionamento |
| --- | --- | --- |
| 100 Open Startups | Direto parcial | Pilotos acessíveis, demandas e entregas avaliadas. |
| 3i Aceleradora | Direto parcial | Validação comercial e histórico de tração. |
| Eventos, redes e indicações | Indireto / substituto | Centralizar histórico e facilitar comparação. |
| Não consumo | Substituto | Reduzir barreira inicial e risco de decisão. |

São hipóteses de diferenciação. Buscamos eliminar taxa de entrada, reduzir custo inicial, elevar transparência e integrar a validação comercial.

StarUP 2.0  /  Projeto Integrador – Parte 2

Monetização e viabilidade

Receitas, tamanho de mercado, custos e evolução comercial

## 5. Modelo de negócio e receitas

O cadastro de startups é gratuito. O teste custa R$ 19,90 por 30–45 dias: R$ 7,99 de comissão StarUP e R$ 11,91 de repasse. A continuidade é opcional, por R$ 34,90/mês, com comissão de 25% (R$ 8,73 arredondados) e repasse de R$ 26,17, antes de taxas e impostos. A divisão de aporte 50/50 é uma proposta condicionada a acordo e análise jurídica, não incluída na projeção.

## 6. Mercado anual — método bottom-up

Base Sebrae 2025: 22.869 startups no Brasil e 1.188 em Pernambuco. Consideramos dois pilotos por startup/ano, conversão de 30% e seis mensalidades médias por conversão. Comissão anual média: 2 × 7,99 + 2 × 0,30 × 6 × 8,73 = R$ 47,408.

| Mercado | Base de cálculo | Comissão anual potencial |
| --- | --- | --- |
| TAM nacional | 22.869 × 47,408 | R$ 1.084.173,55 |
| SAM Pernambuco | 1.188 × 25% × 47,408 | R$ 14.080,18 |
| SOM inicial (12 meses) | 30 × 47,408 | R$ 1.422,24 |

O TAM é nacional, sem filtro; o SAM considera 297 startups elegíveis (25% de Pernambuco). O SOM prevê 30 startups transacionando. O TAM filtrado histórico de R$ 271.043,39 é um cenário alternativo, não o TAM total. A unidade é a startup transacionando, e o pagador é o contratante. Não são receitas realizadas.

## 7. Custos e sustentabilidade

Orçamento técnico: R$ 350/mês (R$ 4.200/ano). Operação total: R$ 1.050/mês (R$ 12.600/ano), incluindo infraestrutura e R$ 200/mês de marketing. A contribuição estimada por piloto é R$ 6,91559 e por mensalidade R$ 7,16269. O SOM inicial de 60 pilotos e 108 mensalidades projeta R$ 1.188,51 de contribuição anual, inferior aos custos. Capital de giro proposto: R$ 3.150 para três meses, sem gastos iniciais adicionais.

## 8. Viabilidade, riscos e roadmap

| Etapa | Prioridade |
| --- | --- |
| 0–3 meses | Homologar, realizar pesquisa e pilotos; validar preço e jornada. |
| 3–6 meses | Revisar regras comerciais, validar futura integração financeira real, conciliação e suporte. |
| 6–12 meses | Crescer com coortes reais, retenção, CAC e margem de contribuição. |
| 1–2 anos | Expandir regionalmente, evoluir recomendações e governança. |

Os 302 testes automatizados locais aprovados não demonstram viabilidade comercial. O ML e os pagamentos foram informados como implementados pela equipe; sua avaliação específica permanece distinta.

Base documental: Plano oficial StarUP 2.0 • Sebrae — levantamento de 2025
