---
document_id: "DOC-PI-05-STARUP-02BA1C9EB088"
title: "Plano de negócio — versão profissional"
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

# Plano de negócio — versão profissional

[← Entrega Parte 2](../README.md)

> StarUP 2.0 • Consolidação documental: 02/12/2026. Documento de origem: `StarUP_Plano_de_Negocio_2.0_Sem_Cabecalho_Rodape.docx`. Os resultados de testes mantêm a data de execução original.

[Arquivo Word editável](../arquivos/StarUP_Plano_de_Negocio_2.0_Profissional.docx)

## Plano de negócio

Plataforma de matchmaking e validação comercial para startups

PROJETO INTEGRADOR • PARTE 2 • 01/12/2026

Faculdade Senac Pernambuco | Análise e Desenvolvimento de Sistemas
5º período • Turma 39 • Semestre 2026.2

Equipe: João Pedro Santana, Victor Torres, Luís Augusto, Marlio Ramos, Guilherme Ramos e Giseli Félix.

### 01. Resumo executivo

Desenvolvemos a StarUP para aproximar startups em fase de validação, contratantes (CPF/CNPJ) e investidores-anjo. Nossa plataforma web instalável (PWA) organiza demandas, propostas, recomendações, entregas e avaliações, permitindo transformar testes de soluções em referências comerciais e oportunidades de continuidade.

| R$ 19,90<br>Piloto de 30 a 45 dias | R$ 34,90<br>Continuidade mensal opcional | 302/302<br>Testes automatizados locais aprovados |
| --- | --- | --- |

### Nossa tese de negócio

Adotamos um modelo híbrido de SaaS e marketplace: cadastro gratuito para startups e monetização por intermediação de pilotos e continuidade contratada. A entrada pelo Recife e por Pernambuco reduz a dispersão comercial e permite evoluir o produto junto a um ecossistema regional de inovação.

### Visão de produto

Nossa visão é conectar necessidades concretas a soluções em validação, com recomendações relevantes, histórico de entregas e avaliações. A inspeção de 02/12/2026 confirma ranking por regras e simulação de contratação. ML treinado e integração financeira real foram informados pela equipe, mas não identificados no código publicado; não homologados.

|  | Diretriz estratégica<br>Priorizar validação comercial, qualidade das entregas e retenção antes de ampliar despesas e território. O modelo é uma proposta de negócio em validação, não uma operação com lucro comprovado. |
| --- | --- |

Plataforma: https://staruppi.vercel.app/
Documentação: https://github.com/starup-pi/starup-documentation

## Mercado e posicionamento

Entender a demanda, selecionar os primeiros clientes e diferenciar nossa proposta.

### 02. Problema e segmentos de clientes

| Segmento | Necessidade | Proposta de valor |
| --- | --- | --- |
| Startups em validação | Conquistar clientes, testar soluções e construir referências. | Pilotos, propostas, feedback, avaliações e oportunidades de contratos. |
| Contratantes CPF/CNPJ | Encontrar soluções adequadas e reduzir risco de adoção. | Comparação de propostas, teste acessível e continuidade opcional. |
| Investidores-anjo | Identificar oportunidades com histórico de entregas e tração. | Consulta discreta a perfis públicos, resultados e avaliações. |

Priorizamos startups com soluções prontas para piloto e empresas com demandas concretas, capacidade de testar e disposição a pagar. Investidores compõem o ecossistema de descoberta e análise; não prometemos retorno financeiro.

### 03. Evidências e hipóteses de mercado

Nosso Customer Discovery e JTBD consolidam pesquisa secundária. A equipe relatou entrevistas com uma startup e um investidor, sem transcrições ou respostas primárias disponíveis para conferência. As personas são instrumentos de projeto; preço, frequência de uso e retenção exigem validação comercial.

### 04. Concorrência e posicionamento

| Alternativa | Tipo de concorrência | Diferencial que buscamos |
| --- | --- | --- |
| 100 Open Startups | Direta parcial | Pilotos acessíveis, demandas e entregas avaliadas. |
| 3i Aceleradora | Direta parcial | Validação comercial e histórico de tração. |
| Eventos, redes e indicações | Indireta / substituta | Centralizar informações e facilitar comparação. |
| Não consumo / solução interna | Substituta | Reduzir custo inicial e risco de decisão. |

|  | Posicionamento<br>Queremos ser a ponte entre soluções em validação e necessidades reais, reunindo teste, entrega, avaliação e descoberta de oportunidades. A superioridade competitiva ainda deve ser demonstrada. |
| --- | --- |

## Produto e modelo de negócio

Da necessidade do contratante à geração de referências e receitas recorrentes.

### 05. Jornada e operação da plataforma

| Etapa | Como geramos valor |
| --- | --- |
| 01  Descoberta e cadastro | Perfis de startup, contratante e investidor; entrada gratuita para startups. |
| 02  Demanda e proposta | Contratante publica necessidade; startup oferece solução e escopo. |
| 03  Recomendação e aceite | Busca, ranking e recomendações ajudam na escolha. A equipe informa ML integrado. |
| 04  Piloto e entrega | Teste comercial de 30–45 dias; execução acompanhada e entrega registrada. |
| 05  Avaliação e continuidade | Contratante avalia de 1 a 5; continuidade opcional mediante contratação. |
| 06  Investidor | Consulta histórico e avaliações com discrição; conexões diretas exigem demonstração específica. |

### 06. Business Model Canvas — síntese operacional

| Bloco | Aplicação na StarUP |
| --- | --- |
| Segmentos e valor | Três públicos conectados pela validação de soluções e referências comerciais. |
| Canais e relacionamento | PWA, prospecção, redes, eventos, autoatendimento e suporte. |
| Receitas e custos | Comissão por piloto e mensalidade; infraestrutura, suporte e aquisição. |
| Recursos-chave | PWA, API Django/DRF, PostgreSQL, equipe, dados e matchmaking. |
| Atividades-chave | Manutenção, captação, evolução das recomendações, suporte e monitoramento. |
| Parcerias-chave | Potenciais incubadoras, instituições, Porto Digital e redes de investidores; provedores de nuvem. |

O BMC e o Lean Canvas finalizados constituem documentos complementares. A integração de pagamentos foi informada pela equipe; cobrança recorrente, conciliação, split e aporte não são declarados homologados sem evidências.

## Receitas e tamanho de mercado

Monetização transparente e projeções bottom-up de comissões anuais.

### 07. Modelo de monetização

| Modalidade | Contratante paga | StarUP | Startup |
| --- | --- | --- | --- |
| Piloto (30–45 dias) | R$ 19,90 | R$ 7,99 | R$ 11,91 |
| Continuidade opcional | R$ 34,90/mês | 25% ≈ R$ 8,73 | R$ 26,17 |
| Aporte proposto | Acordo específico | 50% | 50% |

Os valores são anteriores a taxas e impostos. O piloto é uma cobrança única, sem renovação automática. O aporte 50/50 exige negociação prévia e avaliação jurídica; não equivale a participação societária e fica fora das projeções.

### 08. TAM, SAM e SOM — receita potencial anual

Base Sebrae 2025: 22.869 startups no Brasil e 1.188 em Pernambuco. Utilizamos a startup transacionando como unidade de dimensionamento; quem paga é o contratante. As hipóteses são dois pilotos/ano, conversão de 30% e seis mensalidades médias por conversão.

|  | Comissão média anual por startup<br>2 × R$ 7,99 + 2 × 30% × 6 × R$ 8,73 = R$ 47,408. Preservamos a precisão até o arredondamento do resultado final. |
| --- | --- |

| Recorte | Base de cálculo | Comissão anual |
| --- | --- | --- |
| TAM • Brasil | 22.869 × R$ 47,408 | R$ 1.084.173,55 |
| SAM • Pernambuco | 1.188 × 25% = 297 elegíveis<br>297 × R$ 47,408 | R$ 14.080,18 |
| SOM • 12 meses | 30 × R$ 47,408 | R$ 1.422,24 |

O TAM usa o universo nacional sem filtro de elegibilidade. Os 25% do SAM são uma hipótese, não um dado medido. A meta de 30 startups equivale a 10,10% do SAM elegível; não é conquista realizada. O TAM filtrado histórico de R$ 271.043,39 é apenas uma sensibilidade alternativa.

### Composição do SOM

60 pilotos × R$ 7,99 = R$ 479,40; 18 conversões × 6 mensalidades = 108 mensalidades; 108 × R$ 8,73 = R$ 942,84. Total de comissões: R$ 1.422,24. Volume bruto transacionado projetado: R$ 4.963,20, incluindo os repasses.

## Economia e sustentabilidade

Orçamento previsto, margem unitária e decisão de escala.

### 09. Estrutura de custos

| Item mensal | Estimativa |
| --- | --- |
| Frontend comercial | R$ 110,00 |
| Backend e PostgreSQL | R$ 71,50 |
| Armazenamento e domínio | R$ 14,33 |
| Redis e worker de notificações | R$ 93,50 |
| Reserva de tráfego, backup e e-mail | R$ 60,67 |
| Subtotal técnico | R$ 350,00 |
| Marketing experimental | R$ 200,00 |
| Contabilidade / administração | R$ 200,00 |
| Manutenção e suporte | R$ 300,00 |
| Total operacional (inclui o técnico) | R$ 1.050,00 |

Orçamento anual: R$ 4.200 técnico e R$ 12.600 operacional. Reserva de três meses: R$ 3.150. Valores estimados, sem salários integrais, equipamentos, constituição jurídica ou despesas de expansão. Referência cambial de planejamento: R$ 5,50/US$, não cotação atual.

### 10. Margem de contribuição e ponto de equilíbrio

Simulamos taxa de pagamento média de 2,99% sobre o valor cobrado e provisão tributária de 6% da comissão. São hipóteses, não tarifas contratadas ou enquadramento tributário confirmado.

| Receita unitária | Cálculo da contribuição | Resultado |
| --- | --- | --- |
| Piloto | 7,99 − (19,90 × 2,99%) − (7,99 × 6%) | R$ 6,91559 |
| Mensalidade | 8,73 − (34,90 × 2,99%) − (8,73 × 6%) | R$ 7,16269 |

Equilíbrio técnico: 51 pilotos ou 49 mensalidades/mês. Equilíbrio operacional: 152 pilotos ou 147 mensalidades/mês, se cada modalidade for isolada. Para uma combinação: 6,91559 × pilotos + 7,16269 × mensalidades ≥ 1.050.

## Crescimento e viabilidade

Testar aquisição, mensurar resultados e ajustar o negócio antes da expansão.

### 11. Cenários mensais de operação

| Cenário | Pilotos / mensalidades | Comissões | Contribuição | Após R$ 1.050 |
| --- | --- | --- | --- | --- |
| Conservador | 20 / 5 | R$ 203,45 | R$ 174,13 | −R$ 875,87 |
| Base | 50 / 20 | R$ 574,10 | R$ 489,03 | −R$ 560,97 |
| Expansão | 100 / 60 | R$ 1.322,80 | R$ 1.121,32 | R$ 71,32 |

|  | Leitura de viabilidade<br>O SOM inicial gera R$ 1.188,51 de contribuição anual, abaixo dos R$ 12.600 de custo operacional anual (saldo projetado de −R$ 11.411,49). Precisamos validar preço, frequência, retenção, escala e custos. Os cenários mensais são simulações independentes, não previsões da meta anual. |
| --- | --- |

### 12. Go-to-Market — entrada no mercado

| Canal | Ação planejada | Métrica |
| --- | --- | --- |
| Prospecção direta | Abordar empresas com demandas e startups prontas. | Conversas e demandas qualificadas. |
| Redes e conteúdo | Demonstrar a plataforma e casos autorizados. | Cadastros e ativação. |
| Ecossistema regional | Buscar aproximação com Porto Digital, incubadoras e instituições. | Contatos e oportunidades. |
| Anúncios e indicações | Testar mensagens com orçamento de R$ 200/mês. | CAC e conversão por canal. |

### 13. Plano de lançamento

| Horizonte | Prioridade |
| --- | --- |
| 0–30 dias | Qualificar participantes, revisar jornada e testar pagamentos. |
| 31–60 dias | Executar pilotos autorizados, medir conversão e coletar feedback. |
| 61–90 dias | Acompanhar retenção, conciliação e margem; decidir ajustes. |
| Até 12 meses | Buscar 30 startups transacionando; expansão condicionada à validação. |

Meta inicial: 10 dos primeiros 20 pedidos convertidos em testes pagos, provenientes de pelo menos cinco empresas distintas. Não contamos aceite como pagamento.

## Gestão e evolução

Indicadores, governança, riscos e critérios de decisão.

### 14. Indicadores de desempenho

| Indicador | Medição |
| --- | --- |
| Aquisição e CAC | Cadastros por perfil e origem; gasto de aquisição ÷ novos contratantes pagantes. |
| Ativação e conversão | Pedidos com teste pago ÷ pedidos publicados × 100. |
| Retenção e churn | Continuidade ou nova demanda por coorte; cancelamentos ÷ contratos ativos iniciais. |
| Receita e MRR | Comissões conciliadas, comissões mensais recorrentes e margem. |
| Qualidade e interesse | Entregas no prazo, notas 4–5 e convites confirmados de investidores. |

|  | North Star<br>Entregas aceitas e avaliadas no mês, sem duplicidade. Esse indicador representa valor entregue, não pagamento confirmado. |
| --- | --- |

### 15. Governança e riscos

| Risco | Mitigação / critério |
| --- | --- |
| Baixa adesão ou conversão | Entrevistas e pilotos reais; revisar segmento, preço e canais. |
| Recomendação inadequada | Avaliar entradas, relevância dos rankings e resultados específicos de ML. |
| Pagamentos e privacidade | Validar transações e conciliação; proteger dados e acessos; revisar consentimento. |
| Custos superiores à receita | Controlar orçamento, margem e CAC; condicionar expansão à sustentabilidade. |
| Aportes e conformidade | Avaliação jurídica e acordo prévio; não prometer investimento ou retorno. |

### 16. Roadmap e decisão

Nos próximos 3–6 meses, priorizaremos validação de usuários, pagamentos e regras comerciais; de 6–12 meses, crescimento com coortes reais; em 1–2 anos, expansão regional e evolução de recomendações e governança. Os 302 testes locais aprovados sustentam a rodada técnica, mas não substituem homologação nem validação de demanda.

Base de planejamento: documentação oficial StarUP 2.0, BMC e Lean Canvas revisados, relatório de testes de 01/12/2026, Go-to-Market e estudo Sebrae 2025. Premissas e metas são projeções da equipe.
