---
document_id: "DOC-PI-05-STARUP-29DF853CFA40"
title: "High Tech — algoritmo de matchmaking e evolução de ML"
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

# High Tech — algoritmo de matchmaking e evolução de ML

[Relatório High Tech](regras-de-negocio-e-high-tech.md) · [Inspeção da main](inspecao-github.md) · [Testes complementares](../qualidade/validacao-complementar/README.md)

## Implementação verificável

O cálculo `calculate_match_score(category_match, average_rating, completed_tests)` em [matchmaking.py](https://github.com/starup-pi/starup-backend/blob/e2093451db2893da1ceda861584b6fdc2cd0f3b3/src/starup_backend/matchmaking.py) usa:

`S = round(100 × (0,25C + 0,35M + 0,25E + 0,15T), 1)`, limitado a 0–100.

| Fator | Peso | Regra |
|---|---:|---|
| C — setor | 25% | 1 se compatível; 0,2 caso contrário; comparação normalizada de categoria |
| M — avaliações | 35% | média/5, limitada a 0–1; 0,5 sem avaliação |
| E — experiência | 25% | min(1; 0,4 + 0,2 × min(N;3)) |
| T — maturidade | 15% | 1 − exp(−0,5N); N = entregas concluídas |

Com setor compatível, nota 5 e uma entrega, o score é 80,9; sem avaliações/entregas e setor compatível, é 52,5. Selo: nota ≥4 e pelo menos uma entrega. Desempate: score, nota, entregas, nome e UUID. A vitrine geral de investidores usa C=1, não uma tese pessoal. O ranking não mede retorno financeiro ou auditoria independente. As oito verificações isoladas anteriores passaram; não são testes de um modelo treinado.

## Evolução de Machine Learning — proposta de engenharia, não implantação

| Etapa | Entregável verificável |
|---|---|
| Definir objetivo | Ranking de relevância por segmento, estágio, localização, capital e preferências consentidas |
| Coletar dados | Inventário, origem, base legal, retenção e amostra sem identificadores diretos |
| Preparar | Separação temporal treino/validação/teste; impedir vazamento de informações futuras |
| Treinar | Modelo, versão do código, hiperparâmetros, semente, hash de artefato e baseline determinística |
| Avaliar | Precision@K, Recall@K, NDCG@K, cobertura, latência e análise de vieses; metas antes do teste |
| Implantar | Registro da versão, fallback para regras, explicabilidade e monitoramento de deriva |
| Aceitar | Comparação reproduzível com baseline e aprovação técnica registrada |

Não há dataset, modelo, métrica ou endpoint ML treinado comprovado na main consultada. A declaração de implementação exige código correspondente e teste reproduzível antes de mudar o status. Não se fabricam métricas ou dados de usuários.
