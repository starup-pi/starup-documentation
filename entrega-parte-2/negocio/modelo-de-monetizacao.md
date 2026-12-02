---
document_id: "DOC-PI-05-STARUP-AF8D7EC2390B"
title: "Modelo e análise de monetização"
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

# Modelo e análise de monetização

[← Entrega Parte 2](../README.md)

> StarUP 2.0 • Consolidação documental: 02/12/2026. Documento de origem: `StarUP_Monetizacao_2.0_Identidade_Visual.docx`. Os resultados de testes mantêm a data de execução original.

[Arquivo Word editável](../arquivos/StarUP_Monetizacao_2.0_Identidade_Visual.docx)

StarUP 2.0  /  PROJETO INTEGRADOR – PARTE 2

Modelo de monetização

Estratégia de receitas, precificação e sustentabilidade

Faculdade Senac Pernambuco | Análise e Desenvolvimento de Sistemas
5º período • Turma 39 • Semestre 2026.2 • 01/12/2026

Equipe: João Pedro Santana, Victor Torres, Luís Augusto, Marlio Ramos, Guilherme Ramos e Giseli Félix.

Conectamos startups em validação, contratantes (CPF/CNPJ) e investidores-anjo. Nossa plataforma organiza demandas, propostas, recomendações, testes, entregas e avaliações. As empresas são o foco inicial da cobrança; investidores acompanham resultados públicos com discrição.

### 1. Venda única

| Ponto do modelo | Aplicação na StarUP |
| --- | --- |
| Como funciona | O cliente paga uma vez por um produto, acesso ou serviço. |
| Aplicação | Contratação de um piloto com prazo e entrega definidos. Cada novo teste é uma nova compra; não concede acesso pago permanente à plataforma. |
| Vantagem | Receita por contratação, sem exigir mensalidade inicial. |
| Desafio | Manter novas contratações para sustentar as receitas. |
| Geração de valor | O valor é contínuo: empresas podem contratar novos testes e startups podem atender outras empresas. A venda isolada é uma parte do modelo. |

### 2. Assinatura

| Ponto do modelo | Aplicação na StarUP |
| --- | --- |
| Como funciona | Continuidade opcional de R$ 34,90/mês após o teste de R$ 19,90, de 30 a 45 dias. |
| Vantagem | Comissões recorrentes e maior previsibilidade de receita. |
| Desafio | A startup precisa manter utilidade, benefícios, suporte e correções acordados. |
| Valor recorrente | A mensalidade remunera a continuidade da solução da startup, mediante aprovação e contratação expressa do cliente, sem renovação automática do teste. |

## Acesso e transações

Modelos de aquisição, uso e intermediação financeira.

### 3. Freemium

| Ponto do modelo | Aplicação na StarUP |
| --- | --- |
| Como funciona | Acesso básico gratuito e possibilidade futura de recursos premium. |
| Parte gratuita | Cadastro, publicação de necessidades, consulta de oportunidades e envio de propostas conforme o perfil. Consulta de investidores gratuita nesta fase. |
| Vantagem | Reduzir barreiras para entrada de empresas, startups e investidores. |
| Desafio | Converter participação gratuita em contratações reais. |
| Oferta premium futura | Acompanhamento de múltiplos testes e comparação de resultados podem gerar valor adicional. Precisam ser validados. A mensalidade de R$ 34,90 não é um plano premium da plataforma: remunera o serviço contínuo da startup. |

### 4. Pay-per-use e comissão

| Ponto do modelo | Aplicação na StarUP |
| --- | --- |
| Pagamento por uso | A empresa paga ao contratar um teste; não há taxa adicional ao preço informado. |
| Comissão do teste | Dos R$ 19,90 pagos, R$ 7,99 pertencem à StarUP e R$ 11,91 à startup. |
| Comissão recorrente | 25% de R$ 34,90 = R$ 8,725. Arredondamos para R$ 8,73 e o saldo de R$ 26,17 fica com a startup. |
| Vantagem | Teste acessível; a empresa decide se deseja contratar a continuidade. |
| Desafio | Obter volume e margem suficientes, controlar taxas, impostos, repasses e devoluções. |
| Participação na transação | Intermediamos a contratação e recebemos comissão. A hipótese de divisão de aportes 50/50 é distinta da cobrança por serviços e exige acordo e análise jurídica. |

|  | Situação tecnológica<br>A inspeção de 02/12/2026 confirma ranking por regras e simulação de contratação. ML treinado e integração financeira real foram informados pela equipe, mas não identificados no código publicado; não homologados. |
| --- | --- |

## Marketplace e novas receitas

Modelo central da plataforma e alternativas de expansão.

### 5. Marketplace e intermediação

| Ponto do modelo | Aplicação na StarUP |
| --- | --- |
| Como funciona | Aproximamos três grupos: contratantes, startups e investidores. |
| Contratantes | Apresentam necessidades, comparam propostas, contratam testes, acompanham entregas e avaliam de 1 a 5. |
| Startups | Apresentam soluções, executam entregas, recebem pelos serviços e constroem referências comerciais. |
| Investidores | Consultam perfis públicos, históricos e avaliações sem expor seu perfil ao público. Podem acompanhar as startups desde o início. |
| Receita | Comissões de R$ 7,99 por piloto e 25% por mensalidade; aporte 50/50 apenas como hipótese condicionada. |
| Vantagem e desafio | Criamos valor para os três lados; precisamos de oferta qualificada, demandas reais e contratações para gerar receita. |
| Quem chega primeiro? | Priorizamos startups com soluções prontas e depois prospectamos empresas com necessidades compatíveis. Os três grupos podem se cadastrar desde o início. |

### 6. Licenciamento, publicidade e serviços

| Ponto do modelo | Aplicação na StarUP |
| --- | --- |
| Licenciamento | Possível versão institucional para programas de inovação; requer desenvolvimento, negociação e validação próprios. |
| Publicidade | Hipótese futura quando houver audiência suficiente. Anúncios identificados, sem interferir nas avaliações ou no ranking. |
| Serviços adicionais | Orientação de uso e organização de testes, opcionais e com orçamento separado. |
| Modelo híbrido | Combina marketplace, cobrança por piloto e comissão sobre continuidade. As receitas adicionais não integram a projeção-base. |

## Modelo escolhido e preços

Marketplace + cobrança por contratação + recorrência opcional.

|  | Decisão de monetização<br>Escolhemos o modelo 5 (marketplace), combinado ao modelo 4 (pay-per-use e comissão) e ao modelo 2 (assinatura opcional do serviço). O acesso básico permanece gratuito. |
| --- | --- |

### Tabela comercial de lançamento

| Modalidade | Cliente paga | StarUP | Startup |
| --- | --- | --- | --- |
| Cadastro e participação básica | Grátis | — | — |
| Piloto de 30 a 45 dias | R$ 19,90 | R$ 7,99 | R$ 11,91 |
| Continuidade opcional | R$ 34,90/mês | 25% ≈ R$ 8,73 | R$ 26,17 |
| Aporte — hipótese futura | Acordo específico | 50% | 50% |

Valores antes de taxas e impostos. A comissão está incluída no preço; não é uma cobrança adicional. Na continuidade, o arredondamento da comissão é feito por transação e a startup recebe o saldo.

### Regras de contratação e operação

| Etapa | Regra de negócio |
| --- | --- |
| 01 \| Escopo | Piloto simples de solução pronta, com prazo, entrega, limites de uso e suporte acordados antes do início. |
| 02 \| Contratação | Pagamento único de R$ 19,90 pelo período integral de 30 a 45 dias. A startup aceita previamente a divisão e verifica seus custos. |
| 03 \| Entrega | Execução e entrega registradas, digital ou física conforme acordo, com avaliação do contratante. |
| 04 \| Continuidade | R$ 34,90/mês informado antes do teste. Inicia somente com autorização expressa; sem continuidade, encerra-se sem mensalidade posterior. |
| 05 \| Serviços especiais | Desenvolvimento sob medida exige orçamento separado. Definir responsabilidades por taxas, impostos e devoluções antes da cobrança. |

Fluxo vigente: demanda → proposta → recomendação → aceite → pagamento → piloto → entrega e avaliação → continuidade opcional. A integração dos pagamentos foi informada pela equipe; a conciliação e as modalidades específicas ainda exigem validação própria.

## Economia da operação

Receita própria, custos e ponto de equilíbrio.

### Receita bruta de comissões por mês

| Pilotos pagos | Comissão StarUP | Mensalidades ativas | Comissão StarUP |
| --- | --- | --- | --- |
| 50 | R$ 399,50 | 50 | R$ 436,50 |
| 100 | R$ 799,00 | 100 | R$ 873,00 |
| 200 | R$ 1.598,00 | 200 | R$ 1.746,00 |
| 300 | R$ 2.397,00 | 300 | R$ 2.619,00 |

Exemplo: 100 pilotos + 100 mensalidades = R$ 1.672,00 de comissões brutas no mês. O valor repassado às startups não é receita própria da StarUP.

### Custos estimados alinhados ao plano de negócio

| Item | Mensal | Anual |
| --- | --- | --- |
| Infraestrutura técnica (nuvem, dados, domínio, armazenamento, notificações e reserva) | R$ 350,00 | R$ 4.200,00 |
| Marketing experimental | R$ 200,00 | R$ 2.400,00 |
| Contabilidade e administração | R$ 200,00 | R$ 2.400,00 |
| Manutenção e suporte | R$ 300,00 | R$ 3.600,00 |
| Total operacional (inclui o técnico) | R$ 1.050,00 | R$ 12.600,00 |

Estimativas, não despesas comprovadas; não incluem salários integrais, equipamentos, constituição jurídica ou expansão. Reserva de três meses: R$ 3.150,00.

### Margem de contribuição e equilíbrio

Premissas de simulação: 2,99% sobre o pagamento bruto e 6% de provisão tributária sobre a comissão, assumindo ambas a cargo da StarUP. Não são tarifas contratadas.

| Modalidade | Cálculo unitário | Contribuição |
| --- | --- | --- |
| Piloto | 7,99 − 19,90 × 2,99% − 7,99 × 6% | R$ 6,91559 |
| Mensalidade | 8,73 − 34,90 × 2,99% − 8,73 × 6% | R$ 7,16269 |

Equilíbrio técnico: 51 pilotos ou 49 mensalidades/mês. Equilíbrio operacional: 152 pilotos ou 147 mensalidades/mês, em modalidades isoladas. Combinação: 6,91559 × pilotos + 7,16269 × mensalidades ≥ 1.050.

No exemplo original de R$ 3.000/mês, seriam 376 pilotos antes das taxas; após os custos variáveis simulados, 434. Esse exemplo não substitui o orçamento vigente de R$ 1.050/mês.

## Mercado e investidores

Projeção anual de receitas e limites da intermediação.

### TAM, SAM e SOM — metodologia vigente

Base de planejamento de 2025: 22.869 startups no Brasil e 1.188 em Pernambuco. A startup transacionando é a unidade de dimensionamento; o contratante é quem paga. Premissas: 2 pilotos por ano, 30% de conversão e 6 mensalidades por conversão.

|  | Comissão anual média por startup<br>2 × R$ 7,99 + 2 × 30% × 6 × R$ 8,73 = R$ 47,408. Mantemos a precisão até o arredondamento final. |
| --- | --- |

| Mercado | Base de cálculo | Comissões anuais |
| --- | --- | --- |
| TAM \| Brasil | 22.869 × 47,408 | R$ 1.084.173,55 |
| SAM \| Pernambuco | 1.188 × 25% = 297; 297 × 47,408 | R$ 14.080,18 |
| SOM \| 12 meses | 30 × 47,408 | R$ 1.422,24 |

A elegibilidade de 25% é hipótese, e 30 startups equivalem a 10,10% do SAM. O SOM estima 60 pilotos, 18 conversões e 108 mensalidades. Volume bruto: R$ 4.963,20. Contribuição: R$ 1.188,51/ano; saldo após operação: −R$ 11.411,49. A meta inicial não sustenta o orçamento; precisamos validar escala, preço, retenção e custos.

### Participação dos investidores

| Ponto | Aplicação na StarUP |
| --- | --- |
| Quando entram | Desde o cadastro, durante ou após os testes, com consulta gratuita de entregas e avaliações públicas. |
| Quanto pagam | Não pagam pelo piloto nem pela mensalidade da empresa. Cadastro e consulta básicos gratuitos. |
| Valor para startup | Visibilidade e referências podem estimular conversas; avaliações não garantem investimento. |
| Aporte proposto | Exemplo: de R$ 10.000, R$ 5.000 à StarUP e R$ 5.000 à startup, antes de taxas e impostos. Depende de acordo prévio e avaliação jurídica, com negociação externa; não determina participação societária. |

Não incluímos aportes, licenciamento, publicidade ou serviços extras no TAM/SAM/SOM. Não presumimos intermediação financeira de investimentos homologada.

## Canvas de monetização

Síntese dos sete campos do modelo e critérios de validação.

| Campo | Definição StarUP 2.0 |
| --- | --- |
| 01 \| Cliente pagador | Empresa contratante da solução da startup; acesso básico gratuito para os demais perfis. |
| 02 \| Valor recebido | Testar uma solução para uma necessidade real e continuar usando se trouxer benefícios. |
| 03 \| Modelo escolhido | Híbrido: marketplace, cobrança por piloto e participação nas mensalidades. |
| 04 \| Unidade de cobrança | Por piloto contratado e por contrato mensal ativo pago. |
| 05 \| Frequência | Pagamento único de 30 a 45 dias; mensalidade somente após contratação da continuidade. |
| 06 \| Hipótese de preço | R$ 19,90/piloto (StarUP R$ 7,99); R$ 34,90/mês (StarUP 25%, arredondado a R$ 8,73). |
| 07 \| Justificativa | Preço de entrada baixo reduz barreiras; recorrência depende dos benefícios entregues pela startup. |
| Receita adicional proposta | Divisão de aporte 50/50, condicionada a acordo prévio e avaliação jurídica; fora das projeções-base. |

### Validação comercial e indicadores

| Indicador | Como acompanharemos |
| --- | --- |
| Conversão inicial | 10 dos primeiros 20 pedidos com pagamento confirmado (50%), de pelo menos cinco empresas distintas. |
| Retenção e MRR | Continuidade, segundo pagamento, cancelamentos e comissões recorrentes conciliadas. |
| Aquisição e qualidade | CAC por contratante pagante, origem dos cadastros, entregas no prazo e avaliações 4–5. |
| Sustentabilidade | Comissões após taxas, devoluções e provisões versus despesas; margem por modalidade. |

### Conclusão

Nosso modelo combina intermediação e continuidade opcional. Validaremos a disposição a pagar, a permanência dos clientes, a cobertura de custos e a capacidade de aquisição. A inspeção de 02/12/2026 confirma ranking por regras e simulação de contratação. ML treinado e integração financeira real foram informados pela equipe, mas não identificados no código publicado; não homologados.

Base de alinhamento: Canvas de Monetização original, BMC e Lean Canvas atualizados, plano de negócio e Go-to-Market 2.0 e TAM/SAM/SOM corrigido. Valores e metas são premissas de planejamento.
