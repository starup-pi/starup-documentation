---
document_id: "DOC-PI-05-STARUP-A9DA864B30A9"
title: "Atualização vigente — StarUP 2.0"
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

# Atualização vigente — StarUP 2.0

[← Entrega Parte 2](README.md)

**Consolidação: 02/12/2026. Resultados técnicos locais: 01/12/2026.** A versão oficial continua 2.0. Esta seção é a referência para interpretar os registros históricos dos módulos 00–16; não apagamos nem reescrevemos os resultados anteriores.

| Assunto | Registro vigente | Limite |
| --- | --- | --- |
| Machine Learning | Implementação relatada em 01/12; não identificada no código publicado em 02/12. | O algoritmo publicado é determinístico; modelo treinado, dataset, métricas e deploy não comprovados. |
| Pagamentos | PR #2 do frontend implementa simulação de contratação com consentimento. | Integração real relatada pela equipe, não identificada na main: sem API financeira, cobrança, contrato persistido ou repasse comprovado. |
| Matchmaking | Regras de score e ranking identificadas na baseline; suíte local aprovada. | Conexão bilateral startup–investidor por tese, capital e estágio não comprovada integralmente. |
| Mercado | TAM R$ 1.084.173,55; SAM R$ 14.080,18; SOM R$ 1.422,24. | Projeções anuais de comissões; TAM sem filtro, SAM com elegibilidade de 25% hipotética. |
| Modelo comercial | Piloto R$ 19,90 (StarUP R$ 7,99); continuidade opcional R$ 34,90 (StarUP R$ 8,73). | Aporte 50/50 proposto, não participação societária, sujeito a acordo e análise jurídica. |
| Testes | 257/257 backend + 45/45 frontend = 302/302 locais. | Não equivale a 100% de cobertura ou de homologação. |
| Publicação | PR nº 1 incorporou documentação original em 01/12. | Esta atualização será publicada por novo PR; não é deploy do software. |
| Web Push | Automação local aprovada. | Recebimento em PROD falhou no histórico; reteste real não comprovado. |
| Equipe | João Pedro, Luís Augusto, Victor Torres, Marlio Ramos, Guilherme Ramos e Giseli Felix. | Papéis oficiais no README do repositório. |

## Consistência documental

Os documentos antigos com expressões “ML em implementação”, “pagamentos fora do MVP” ou TAM filtrado continuam como histórico da baseline, não como retrato da main em 02/12. O relato da equipe é preservado como procedência, não evidência de implementação publicada. A inspeção de código prevalece para o estado verificável. Não reatribuímos commits históricos nem alteramos resultados de testes.

## Validações ainda necessárias

- Homologar especificamente ML: versão, entradas, algoritmo, métricas e resultados reproduzíveis.
- Demonstrar integração dos pagamentos, confirmar valores, autorização da continuidade, conciliação, repasses e tratamento de falhas, sem publicar dados financeiros.
- Demonstrar interesses, matches e conexões com investidores, filtros e dashboards exigidos na rubrica.
- Registrar testes com usuários reais, consentimento, feedback e resultados; retestar Web Push e restauração do ambiente atual; registrar aceite formal.

[Relatório de testes](qualidade/relatorio-de-execucao-dos-testes.md) · [Matriz de avaliação](avaliacao/README.md).


## Verificação complementar — 02/12/2026

[Resultados e plano de fechamento](qualidade/validacao-complementar/README.md): 30 testes de frontend histórico e 8 verificações isoladas de score/ranking aprovados; comparação de commits realizada; acesso publicado e regressão integrada bloqueados. Os 302 testes e 37 evidências de 01/12 permanecem como histórico separado.

## Inspeção conclusiva da main em 02/12

[Fontes e commits](tecnica/inspecao-github.md) · [High Tech e ML](tecnica/matchmaking-e-ml.md) · [Assinaturas e pagamentos](tecnica/assinaturas-e-pagamentos.md). Esta inspeção prevalece sobre alegações anteriores de integração: a main confirma simulação, não cobrança real; confirma algoritmo de ranking, não ML treinado.
