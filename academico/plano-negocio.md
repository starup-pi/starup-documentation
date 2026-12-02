---
document_id: "DOC-PI-05-STARUP-0FF83CA6D008"
title: "3. Plano de negócio, pesquisa, validação e estratégia"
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
document_type: "HISTORICO_CONSOLIDADO"
source_scope: "Consolidação documental; evidências e limites no conteúdo"
---

# 3. Plano de negócio, pesquisa, validação e estratégia

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026:** [Plano atualizado](../entrega-parte-2/negocio/plano-de-negocio.md) · [Go-to-Market](../entrega-parte-2/negocio/go-to-market.md) · [Monetização](../entrega-parte-2/negocio/modelo-de-monetizacao.md) · [TAM/SAM/SOM vigente](../entrega-parte-2/negocio/tam-sam-som.md). O TAM vigente é R$ 1.084.173,55, sem filtro nacional; o TAM filtrado histórico não deve ser usado para a entrega atual. [Registro vigente](../entrega-parte-2/atualizacao-vigente.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../README.md) · [Resultados vigentes](../evidencias-publicas/README.md) · [Matriz acadêmica](avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

### Nossa consolidação acadêmica, de produto e de evidências

> Fonte interna: `documentacao/edicao_4.2/01_Consolidacao_academica_e_produto.md`. Conteúdo consolidado de planejamento e defesa. Datas e estados de execução referem-se à revisão de origem; os resultados vigentes estão na seção 1. Projeções de mercado não são receitas observadas.

#### Identificação, propósito e recorte
Nosso projeto conecta startups com soluções prontas para validação a contratantes PF/PJ e investidores. A necessidade central é reduzir a falta de referências comerciais por meio de pilotos, entregas e avaliações. Apresentamos o MVP como uma plataforma web responsiva/PWA; não como auditoria financeira, promessa de retorno, plataforma de negociação de valores mobiliários ou garantia de investimento. Nexora permanece como denominação histórica; StarUp/StarUP identifica o produto vigente.

#### Reconciliação dos materiais acadêmicos
| Material original | Contribuição incorporada | Interpretação vigente |
|---|---|---|
| Análise Estratégica Nexora, pp. 1–5 | Tendência, mudança, públicos, problema e oportunidade | Contexto de ideação; mentor, editais, eventos e instrumentos de investimento são possibilidades, não funções comprovadas |
| Design Thinking, pp. 1–2 | Empatia, dores, persona Heitor, validação de problema | Persona e pesquisa secundária; não tratamos falas ilustrativas como transcrições |
| Customer Discovery & JTBD, pp. 1–6 | Hipóteses, roteiro de 14 perguntas, análise, JTBD e fontes | A p. 4 informa expressamente pesquisa na internet, não respostas ao questionário; a hipótese antiga de assinatura das startups cede lugar ao modelo final |
| Lean Canvas, pp. 1–3 | Problema, segmentos, solução, valor, canais, receitas, custos, indicadores | Preço e escopo final; intermediação depende de negociação externa |
| BMC, p. 1 (três cópias idênticas) | Nove blocos do negócio | Um conteúdo substantivo, três originais mantidos para rastreabilidade |
| Monetização, pp. 1–7 | Venda única, assinatura, freemium, comissão e proposta híbrida | Valores planejados; acesso básico gratuito e continuidade opcional |
| KPI/OKR individual, pp. 1–3 | Conversão de pedidos em testes pagos e meta de 10/20 | Atividade individual de Giseli Felix; meta coletiva não é resultado observado |
| Pitch, pp. 1–11 | Problema, personas, solução, diferenciais, mercado, modelo e equipe | Fonte de apresentação; projeções e funcionalidades planejadas não são resultados comerciais comprovados |
| Relatório de execução v1.3, pp. 1–16 | Testes DEV/PROD históricos, 33 figuras e falha de Web Push | Preservamos resultados e defeitos; não os atribuímos à versão atual sem reteste |
| Figma, identidade e demonstração | Marca, visão geral e amostras de interface | Referência visual; não é teste de campo nem prova de todos os frames implementados |

#### Regras vigentes de negócio
| ID | Regra | Critério e situação |
|---|---|---|
| RN-01 | Três perfis: contratante PF/PJ, startup, investidor | Permissões específicas; investidor não aparece publicamente; não confundir privacidade pública com anonimato perante o sistema |
| RN-02 | Contratante publica demanda; startup apresenta proposta | Fluxo funcional documentado; aceite de proposta não prova pagamento |
| RN-03 | Teste comercial planejado por 30–45 dias, preço único R$ 19,90 | StarUP R$ 7,99; startup R$ 11,91; antes de taxas/impostos |
| RN-04 | Continuidade opcional R$ 34,90/mês | Consentimento após teste; sem renovação automática do piloto; comissão 25% = R$ 8,725, arredondada para R$ 8,73, repasse residual R$ 26,17 |
| RN-05 | Investimento proposto: 50% StarUP, 50% startup | Somente mediante acordo prévio, avaliação jurídica e modelo contratual; não é percentual societário nem operação implementada |
| RN-06 | Entrega e avaliação 1 a 5 | Histórico de atividade; avaliação não prova economia nem auditoria independente |
| RN-07 | Matching por regras de pontuação | Heurística determinística; ML treinado não comprovado, evolução descrita no bloco 1 |
| RN-08 | Pagamentos, assinatura, investimento, chat, editais, eventos, mentor independente | Fora do MVP comprovado; não apresentamos como ativos |

#### Nossa validação de problema e aprendizagem
Registramos duas categorias distintas de evidência. Primeiro, nosso Customer Discovery documenta pesquisa secundária e JTBD; segundo, informamos realização de entrevistas com uma startup e um investidor, sem registros primários entregues para auditoria. Não atribuímos respostas ou datas. Os cenários sintéticos da edição 3.3 são exercícios de aplicação do protocolo e não resultados de participantes reais. Não recebemos feedback adicional dos professores conforme relato da equipe.

| Hipótese | Síntese de evidência disponível | Decisão de produto |
|---|---|---|
| H1 — falta de referência dificulta vendas | Pesquisa secundária e análise de mercado indicam problema plausível | Manter entrega e avaliação como núcleo do MVP; testar prioridade com amostra real |
| H2 — contratante deseja testar com risco menor | Persona, JTBD e Canvas | Testar clareza e disposição a pagar; não declarar conversão |
| H3 — investidor valoriza histórico e discrição | Pesquisa secundária e persona Felipe | Manter consulta de perfil e histórico; não prometer investimento |
| H4 — ranking reduz esforço de busca | Heurística existente e testes históricos | Medir relevância antes de treinar ML |
| H5 — monetização é sustentável | Cenários financeiros 3.2; nenhum faturamento comprovado | Validar preço, custos, conversão, retenção e conformidade antes do lançamento |

#### Indicadores e prestação de contas
Nossa meta inicial é converter 10 dos primeiros 20 pedidos em testes efetivamente pagos, provenientes de pelo menos 5 empresas. Medimos pedidos únicos, não propostas. Numerador requer pagamento conciliado com ID do pedido; denominador é o total publicado da coorte. Sem confirmação financeira, a taxa observada permanece não mensurada. A continuidade exige consentimento, confirmação financeira e contrato ativo; churn usa cancelamentos sobre contratos ativos no início do período; CAC divide gasto de aquisição pelo número de novos clientes pagantes; comissão líquida desconta taxas, estornos e tributos aplicáveis. A North Star proposta é a contagem mensal de entregas aceitas e avaliadas. Seguimos os cálculos e premissas do estudo de mercado e finanças 3.2; não somamos valores de mercado com receita realizada. A governança do modelo de investimentos e cobrança depende de aprovação jurídica.

#### Decisões de consolidação
Mantemos originais e a grafia de autoria de cada um. A lista de equipe de referência é a dos seis integrantes do pitch: Giseli Felix, Guilherme Ramos, João Pedro, Luís Augusto, Marlio Ramos e Victor Torres. A composição vigente foi confirmada pela equipe; não atribuímos contribuições sem comprovação. Conservamos os dez PDFs reenviados por identidade SHA-256 e as quatro imagens reenviadas no ZIP de identidade. O inventário registra o vínculo exato. Os planos e projeções financeiros são acadêmicos, não compromissos contratuais. O nome do site atualmente indicado é `staruppi.vercel.app`; não inferimos commit implantado a partir de endereço.

### StarUp — nosso dossiê de entrega acadêmica e técnica

> Fonte interna: `documentacao/edicao_4.1/01_Dossie_final.md`. Conteúdo consolidado de planejamento e defesa. Datas e estados de execução referem-se à revisão de origem; os resultados vigentes estão na seção 1. Projeções de mercado não são receitas observadas.


Faculdade Senac Pernambuco | Análise e Desenvolvimento de Sistemas | 5º período, turma 39 | 2026.2 | Edição 4.1 — 01/12/2026

**Grandes ideias, grandes resultados.**

#### 1. Apresentação, propósito e escopo

Desenvolvemos a StarUp para aproximar startups em validação, contratantes (CPF/CNPJ) e investidores. Nosso objetivo é reduzir a dificuldade de conquistar primeiros clientes e reunir referências comerciais por meio de demandas, propostas, entregas e avaliações. Não prometemos retorno financeiro, auditoria independente de ganhos ou garantia de investimento. Preservamos Nexora como nome histórico de ideação e gestão; adotamos StarUp como nome textual vigente e mantemos a grafia gráfica StarUP na marca original. Nosso desafio acadêmico integra FullStack, Empreendedorismo, Governança e Verificação e Validação, conforme a apresentação de Geraldo Gomes (p. 8). O desafio menciona mentores: nosso recorte atual não possui um perfil de mentor independente. Propomos justificar essa exclusão na banca, sem afirmar que foi aprovada.

#### 2. Nossa equipe e responsabilidades

Adotamos as funções declaradas no pitch (p. 10), sem inferir autoria de commits ou participação a partir de mera atribuição de cartão. Registramos como referência operacional:

| Integrante | Papel declarado | Entrega que submetemos à revisão |
|---|---|---|
| João Pedro | CTO / líder técnico | Arquitetura, revisão técnica e coordenação do release |
| Victor Torres | Frontend | Interface, PWA, testes e revisão de responsividade |
| Luís Augusto | Backend | Django, API, PostgreSQL, migrações e regressão |
| Marlio Ramos | Líder de documentação | Dossiê, rastreabilidade, requisitos acadêmicos e controle documental |
| Guilherme Ramos | Líder de UX/UI e Desenvolvedor Backend | Protótipos, interface, usabilidade, acessibilidade e desenvolvimento backend |
| Giseli Felix | Apresentação, Apoio Geral, Figma e Documentação | Pitch, apresentação, apoio geral, Figma e documentação |

Utilizamos os seis nomes confirmados para a composição vigente da equipe. As funções operacionais da tabela são propostas de responsabilidade, não certificação de trabalho individual. Mantemos o Trello original restrito por conter dados de membros e atividades. Extraímos 144 cartões, 410 ações, seis membros, 12 listas abertas; 124 cartões não arquivados em listas abertas, dos quais 84 marcados como concluídos. Tratamos a marcação como registro administrativo, não como prova de homologação. A última atividade exportada foi em 03/11/2026, 21h00 no Recife (04/11 UTC). Não extrapolamos a participação individual. Apresentaremos contribuições verificáveis por histórico original, tarefas e artefatos; presença e avaliação 360° são competências avaliadas externamente.

#### 3. Problema, público e pesquisa

Identificamos três necessidades relacionadas: startups precisam comprovar valor e conquistar referências; contratantes precisam descobrir soluções compatíveis e reduzir riscos de adoção; investidores precisam de informações públicas sobre entregas e avaliações sem exposição da própria identidade aos demais usuários. Os perfis Heitor, Fernanda e Felipe são personas de projeto, não identificações de entrevistados. Nossa pesquisa secundária está no Customer Discovery (p. 4–6) e no pitch (p. 2–3). O dado de 42% deriva de uma amostra de 101 startups encerradas indicada na documentação; não o generalizamos como taxa universal de falha. Usamos as fontes e denominadores explicitamente informados. Registramos que, conforme relato da equipe, ocorreram entrevistas com uma startup e um investidor. Não possuímos respostas primárias verificáveis, datas ou transcrições; portanto, não atribuímos falas a participantes. Não recebemos feedback adicional dos professores, segundo informação da equipe.

| Hipótese | Síntese do que encontramos | Natureza | Decisão de produto |
|---|---|---|---|
| H1 — ausência de referências dificulta venda | Pesquisa secundária indica a necessidade de provas e referências no B2B | Fundamentação externa, não confirmação local | Registramos entregas e avaliações |
| H2 — contratantes procuram menor risco | Personas e fontes apontam necessidade de confiança e comparação | Hipótese de valor | Priorizamos demandas e propostas |
| H3 — interface é utilizável | Temos vídeo de demonstração e suíte automatizada frontend | Evidência técnica parcial, não teste com usuário | Mantemos testes de usabilidade com critérios pré-definidos |
| H4 — preço é aceito | Temos proposta de R$ 19,90 e R$ 34,90 | Hipótese comercial sem pagamentos observados | Validaremos em piloto autorizado antes de faturar |
| H5 — avaliações apoiam investidores | Pesquisa secundária aponta relevância de tração e clientes | Fundamentação externa | Permitimos consulta de histórico público e preservamos a identidade do investidor |

**Mapa de afinidade:** agrupamos as fontes em confiança e histórico; aquisição de primeiros clientes; risco de contratação; discrição na descoberta; continuidade comercial. **JTBD consolidado:** queremos permitir que a startup demonstre resultados e conquiste contratos; o contratante compare propostas e teste antes da continuidade; o investidor pesquise histórico público sem exposição. Preservamos os jobs funcional, emocional e social do documento original. Não afirmamos que a aceitação do preço, a qualidade do matching ou a utilidade foram confirmadas por entrevistas sem registro.

#### 4. Nossa proposta de valor, modelo de negócio e mercado

Reunimos os BMC, Lean Canvas e análise competitiva dos documentos existentes. A startup oferece solução e recebe avaliações; o contratante publica necessidades e escolhe propostas; o investidor consulta o histórico público. Para divulgar o MVP, planejamos contato direto, eventos, redes de empreendedores e instituições de ensino, sem declarar parcerias firmadas. Nossa proposta é reduzir barreiras de entrada, tornar o primeiro teste acessível e ampliar a transparência de entregas. Compararemos alternativas de inovação aberta (100 Open Startups e outros conectores), eventos, redes de indicações e não consumo. Não prometemos superioridade comercial sem evidência comparativa.

Adotamos o dimensionamento da edição 3.2 com referência ao Sebrae Startups Report Brasil 2025: 22.869 startups Brasil, 1.188 Pernambuco, 640 Recife. Aplicamos hipótese de 25% elegíveis, dois pilotos/ano, conversão de 30% e seis mensalidades por conversão. Receita StarUp por startup transacionando: 2×7,99 + 2×0,30×6×8,73 = R$ 47,408/ano. Nosso TAM filtrado nacional é R$ 271.043,39/ano, SAM Pernambuco R$ 14.080,18/ano e SOM de 30 startups transacionando R$ 1.422,24/ano, projeções condicionais de comissões e não faturamento observado. Explicitamos que o TAM sem filtro é aproximadamente R$ 1,084 milhão no cenário teórico; o SOM depende de capacidade e demanda real.

#### 5. Monetização, orçamento e viabilidade

Planejamos cadastro gratuito; piloto de 30 a 45 dias por R$ 19,90 (R$ 7,99 para StarUp e R$ 11,91 para startup); continuidade opcional por R$ 34,90 por mês (25% de comissão, R$ 8,73 após arredondamento; R$ 26,17 de repasse). Não renovamos automaticamente o piloto. A proposta de divisão 50/50 de aporte depende de negociação, validação econômica e jurídica; não a tratamos como equity nem como receita realizável. Mantemos essa hipótese fora das projeções. Não operamos gateway, split, assinaturas ou oferta de investimento como funções homologadas.

Estimamos R$ 350/mês técnicos (R$ 4.200/ano) e R$ 1.050/mês operacionais (R$ 12.600/ano), incluindo reservas para suporte, divulgação e administração. Usamos US$ 1 = R$ 5,50 como premissa de orçamento, não cotação, e preços públicos/referências da edição 3.2; não temos faturas que comprovem gasto real. A margem simulada, descontando 2,99% do valor bruto e provisão tributária de 6% das comissões, é R$ 6,91559 por piloto e R$ 7,16269 por mensalidade. A operação de R$ 1.050 exige 152 pilotos isolados ou 147 mensalidades isoladas por mês, ou combinação equivalente. O SOM de R$ 1.422,24 não cobre o custo técnico anual. Reconhecemos essa limitação e priorizamos validação antes de expansão; não apresentamos lucratividade comprovada. Planejamos capital de giro de três meses (R$ 3.150), sujeito a revisão de custos, taxas, jurídico, tributos e pessoal. Nosso roadmap preserva validação (0–3 meses), monetização (3–6), crescimento (6–12), expansão e ML (1–2 anos), consolidação (2–3), expansão nacional (3–5), como metas e não resultados.

#### 6. Engenharia de requisitos, processo e aceite

| ID | Necessidade e função | Critério de aceite proposto | Evidência técnica disponível |
|---|---|---|---|
| RF-01 | Conta e autenticação nos três papéis | Campos e permissões coerentes; credenciais nunca públicas | `backend/tests/test_accounts.py`, `frontend/tests/app.test.cjs` |
| RF-02 | Contratante publica demanda | Validação e visibilidade; demais papéis não publicam | `backend/tests/test_marketplace.py`, `backend/tests/test_demand_media.py` |
| RF-03 | Startup envia proposta | Referência à demanda, autor e transição válidos | `backend/tests/test_marketplace.py`, `frontend/tests/app.test.cjs` |
| RF-04 | Contratante escolhe proposta | Apenas proprietário aceita; concorrentes rejeitados conforme regra | `backend/tests/test_marketplace.py`, `backend/tests/test_concurrency.py` |
| RF-05 | Acompanhar execução, entrega e avaliação | Estados válidos; nota de 1 a 5 após entrega; histórico consistente | `backend/tests/test_review_regressions.py`, `backend/tests/test_marketplace.py` |
| RF-06 | Descoberta e matching | Ranqueamento determinístico, compatibilidade e explicação | `backend/tests/test_matchmaking.py`, `backend/tests/test_matchmaking_integration.py` |
| RF-07 | Consulta pública e privacidade | Dados do investidor não aparecem nos recursos públicos | `backend/tests/test_privacy.py`, `backend/tests/test_public_profiles.py` |
| RNF-01 | PWA, responsividade e recuperação | Interface não expõe dados privados em cache | `frontend/tests/service-worker.test.cjs`, `backend/tests/test_pwa.py` |
| RNF-02 | Contrato REST e sessão | GET público conforme schema; mutação autorizada e CSRF | `backend/tests/test_schema.py`, `backend/openapi.yaml` |

Os IDs acima são um índice resumido de entrega 4.1, não substituem os IDs históricos. As referências de testes indicam arquivos existentes, não afirmam nova execução backend. Mantemos requisito de zero exposição indevida, zero defeito crítico aberto no escopo homologado e critérios de desempenho propostos no bloco 3. A qualidade comercial só poderá ser confirmada após a execução correspondente. Comunicação por chat, editais, eventos, pagamentos, contato direto com investidor e ML treinado ficam fora do MVP implementado; data room e conversa no Figma não comprovam entrega. O catálogo histórico de 521 itens é uma lista de escopo documental, não uma rubrica obrigatória de 521 documentos nem uma lista de funções implementadas.

#### 7. Nossa arquitetura e tecnologias

Construímos uma PWA em HTML/CSS/JavaScript que consome a API Django REST Framework. PostgreSQL mantém entidades e relações, integridade e transações; Redis é dependência de cache/operacional. O backend separa `views`, `serializers`, `services`, `selectors` e `models`; a organização evidencia responsabilidades separadas, mas não certifica adesão integral a SOLID. Exemplos de POO: classes de modelos Django e viewsets, herança de mixins, extensões de permissões e serializers. Encapsulamos mutações de negócio em serviços e delegamos a seleção de dados a selectors. A abstração das camadas facilita evolução; a inversão de dependência e substituição de Liskov não foram avaliadas integralmente. Usamos Git/GitHub para versionamento, não consideramos este ZIP histórico completo de commits. Preservamos licenças e commits de origem em `ORIGENS.json`. Renderizamos quatro modelos de referência em SVG e mantemos o Mermaid original. A conferência de relações e estados contra o código é descrita no módulo 06 e no índice de diagramas; não certificamos a arquitetura implantada.

#### 8. Dados, segurança e IA

Mantemos PostgreSQL por sua adequação ao domínio relacional (contas, perfis, demandas, propostas, avaliações), com ORM, migrações e integridade. O frontend usa sessão, CSRF e API; a autorização é decidida no backend, não pelo ocultamento de botões. Utilizamos controles de autenticação, autorização, privacidade e tratamento de dados descritos nos módulos 08–10. Propomos LGPD com minimização, inventário, finalidade, retenção, descarte, atendimento a titulares e resposta a incidentes; não certificamos conformidade. A política `frontend/privacy.html` declara o caráter de protótipo; sua adequação comercial depende de controlador formal, bases legais e canais aprovados. Não publicamos dados privados ou arquivos `.env`.

Nosso matching é heurístico: S = 100 × (0,25C + 0,35M + 0,25E + 0,15T), com setor, avaliações, entregas e maturidade, conforme código e bloco 1. Campos legados `m_auditoria` e `e_economia` não medem auditoria ou economia real. `completed_tests` não conta testes de software. A evolução para Learning-to-Rank exige julgamentos humanos de relevância, amostras e separação temporal, comparação com baseline via NDCG@k/Recall@k, monitoramento de viés de cold-start e de avaliações fictícias, validação online controlada e aprovação. Não temos métrica empírica de acurácia de ML. Mantemos o método e os critérios propostos no bloco 1, sem fabricar treinamento.

#### 9. UX/UI e evidência visual

Preservamos o protótipo Figma, suas quatro imagens exportadas de marca, pitch e vídeo (106,5 segundos, 1280×720). Adotamos amarelo, preto e branco como identidade; não atribuímos as telas do vídeo a um commit publicado verificado. O Figma não veio com frames individuais; usamos a visão geral e os artefatos efetivamente recebidos. Nosso relatório v1.3 documenta testes históricos em Chrome e celular: teclado, foco, contraste amostral, movimento reduzido e responsividade. Leitor de tela e conformidade WCAG 2.2 AA completa permanecem não demonstrados. As 33 figuras complementam as evidências visuais. A demonstração visual não substitui teste com participantes reais. Os seis cenários simulados 3.3 têm finalidade didática e não alimentam taxas observadas.

#### 10. Qualidade, operação e publicação

Conferimos o código e registramos nesta edição: 30 testes frontend aprovados, zero falhas; 118 arquivos Python sintaticamente válidos; 110 IDs únicos em `index.html`; recursos locais e dois ícones PWA presentes; 521 referências documentais existentes; lock resolvido com Python disponível 3.13.5. A baseline 2.0 registra 255 testes backend, 30 frontend, 94 verificações HTTP e restauração sintética. Nosso relatório v1.3 revisado em 25/11 documenta também 255 testes backend em 6,42 s, 30 frontend, 20 exemplos CPF/CNPJ, OpenAPI, jornada PROD, PWA, 33 figuras, desempenho exploratório DEV e defeito aberto de Web Push. Não somamos rodadas nem reapresentamos resultados históricos como regressão 4.1. Ver relatório integrado (`04_Relatorio_integrado_de_testes.md`). Na edição 4.0 tentamos executar backend e navegador, mas faltaram dependências e houve bloqueio de navegação; os resultados de PROD do relatório v1.3 são históricos e não equivalem a novo teste da versão implantada. Registramos a regressão 4.1 em VALIDACAO_PACOTE.json. Entregamos automação CI com PostgreSQL 17, regressão, OpenAPI, lint, auditoria de dependências e navegador com API simulada. Não afirmamos que o workflow foi executado: ele será disparado no GitHub autorizado e seus logs precisam ser analisados.

Mantemos plano de carga e operação, política de backup com RTO/RPO propostos, restauração isolada, protocolo de notificações e plano de incidentes dos blocos 3–4. Não dirigimos novo teste de carga à produção; nosso relatório v1.3 registra carga exploratória em DEV e 82 respostas 429 em 300. O Git Push para repositório novo privado não altera os dois repositórios originais nem publica automaticamente a aplicação. Preservamos materiais originais fora do Git padrão. Verificamos arquivos antes do commit e evitamos credenciais. O guia detalha os passos, e os responsáveis avaliam a prontidão antes de qualquer implantação pública.

#### 11. Indicadores, experimentação e decisões

Nossa North Star proposta é a contagem mensal de entregas aceitas e avaliadas, sem dupla contagem. Acompanhamos aquisição (cadastros qualificados), ativação (primeira demanda), retenção (nova demanda/continuidade), indicação (origem autorizada), receita (comissão confirmada). Nossa meta inicial de conversão é 10 dos primeiros 20 pedidos com teste efetivamente pago, por pelo menos cinco empresas; proposta aceita não comprova pagamento. Em ausência de gateway, registros conciliados são necessários. Acompanhamos churn, CAC, receita líquida, atraso, incidentes e denúncias. Nossa estratégia Lean Startup consiste em construir, medir e aprender com hipóteses, critérios pré-definidos, observações reais e decisões registradas. O ICE de hipóteses, VPC, GTM e plano de experimentação constam da edição 3.1; os números financeiros vigentes são da edição 3.2.

#### 12. Conclusão e defesa acadêmica

Consolidamos um MVP de conexão entre três perfis e uma proposta de negócio que ainda exige validação comercial. Demonstramos o que existe, justificamos o que planejamos, registramos limitações e mantemos evidência rastreável. Defendemos o produto pela coerência entre necessidades, arquitetura, entregas e modelo de negócio, e não pela quantidade de documentos. Propomos apresentar a jornada do contratante, da startup e do investidor com contas sintéticas, explicar o matching e demonstrar a privacidade. Mostramos os resultados técnicos reais e as restrições da edição, sem declarar presença, nota, homologação ou aceites não realizados. Nossa prioridade para os próximos 90 dias é executar regressão e validação de usuários, corrigir problemas críticos, confirmar escopo e validar custos e disposição a pagar. Não prometemos conceito Excelente: a avaliação pertence aos docentes e ao Porto Digital.

#### 13. Referências e navegação

- Plano de Ensino de André Silva, pp. 1, 4–8; Aula 01 — Visão Geral de Geraldo Gomes, pp. 8, 11 e 14–30; pitch StarUP, pp. 2–10; Customer Discovery e JTBD, pp. 1–6; Design Thinking; BMC; Lean Canvas; Monetização (originais em `academico/`).
- Nossa matriz acadêmica atualizada (`02_Matriz_academica_final.md`) e registro de encerramento (`03_Encerramento_e_aceite.md`).
- Mercado, fontes e finanças (`../edicao_3.2/01_Mercado_TAM_SAM_SOM_e_financas.md`); gestão e pitch (`../edicao_3.2/02_Gestao_Trello_pitch_e_identidade.md`); identidade e validação (`../edicao_3.3/01_Validacao_identidade_e_demonstracao.md`).
- Pesquisa e protocolo de experimentos (`../edicao_3.1/03_Validacao_e_evidencias.md`); plano de negócio e GTM (`../edicao_3.1/02_Plano_de_negocio.md`); produto, ML e monetização (`../edicao_3.0/01_Produto_ML_e_monetizacao.md`); governança e operação (`../edicao_3.0/04_Governanca_LGPD_operacao_acessibilidade.md`).
- Guia de publicação (`../../GUIA_GIT.md`); resultados 4.0 (`../../evidencias/edicao_4.0/estrutura.json`); origens (`../../ORIGENS.json`).
- Fontes externas já consultadas na edição 3.2: [Sebrae](https://pe.agenciasebrae.com.br/dados/pernambuco-lidera-crescimento-de-startups-no-brasil/), [Porto Digital](https://portodigital.org/sobre-o-porto-digital/), [Vercel](https://vercel.com/pricing), [Render](https://render.com/pricing), [OWASP ASVS](https://owasp.org/projects/ASVS/), [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm), [CVM — Resolução 88](https://conteudo.cvm.gov.br/legislacao/resolucoes/resol088.html). Mantemos fontes e datas detalhadas nas edições 3.1 e 3.2. Não presumimos que as tarifas ou normas estejam inalteradas após as consultas.

- Nosso relatório integrado v1.3 (`04_Relatorio_integrado_de_testes.md`); matriz de testes (`matriz_testes_25nov.csv`); rastreabilidade RF (`rastreabilidade_requisitos_testes.csv`); 14 lacunas (`rastreabilidade_14_gaps_atualizada.csv`); roteiro de fechamento (`05_Roteiro_de_fechamento_operacional.md`); revisão do catálogo (`06_Revisao_catalogo_e_modelos.md`).

### Nosso registro de entrevistas e respostas do projeto

> Fonte interna: `documentacao/edicao_4.3/01_Entrevistas_e_respostas_do_projeto.md`. Conteúdo consolidado de planejamento e defesa. Datas e estados de execução referem-se à revisão de origem; os resultados vigentes estão na seção 1. Projeções de mercado não são receitas observadas.

Edição 4.3 | Faculdade Senac Pernambuco | ADS | Turma 39 | 01/12/2026

#### Registro de realização
Informamos que realizamos entrevista com uma startup e com um investidor. A realização foi confirmada por integrante da equipe em 01/12/2026. Não dispomos nesta entrega de transcrições, datas exatas, identificação autorizada ou respostas primárias individualizadas. Mantemos essas informações protegidas; não reconstruímos falas ou atribuímos aos participantes respostas que não foram documentadas. Não recebemos feedback adicional dos professores, conforme informação da equipe. O Customer Discovery original, p. 4, identifica seus resultados como pesquisa secundária, não como respostas ao questionário. As respostas a seguir são nossa síntese do projeto, não respostas literais dos entrevistados.

#### Matriz de respostas às 14 questões de Customer Discovery
| Nº | Questão investigada | Nossa resposta de projeto, fundamentada nos materiais | Fonte original |
|---|---|---|---|
| 1 | Perfil da startup | Atendemos startups tecnológicas B2B em validação, com solução pronta para teste. O exemplo Heitor, fundador/CTO de uma solução logística, é persona, não identificação do entrevistado. | Design Thinking p. 2; Pitch p. 3; BMC |
| 2 | Última tentativa de conquistar cliente | Nosso fluxo responde à dificuldade de conquistar primeiros clientes: demanda, proposta, aceite, entrega e avaliação. Não registramos relato específico de tentativa ou desfecho do entrevistado. | Customer Discovery pp. 2–4; Lean Canvas p. 1 |
| 3 | Canais | Consideramos prospecção direta, indicação, redes sociais, eventos e instituições; nosso canal digital concentra vitrine e demandas. | BMC; Lean Canvas p. 2; Customer Discovery p. 4 |
| 4 | Prova de funcionamento | Propomos pilotos de 30–45 dias, entregas registradas e avaliações de 1–5. Não declaramos auditoria independente ou economia financeira comprovada. | Pitch pp. 4, 6; BMC |
| 5 | Maior dificuldade | Identificamos falta de referências comerciais e confiança como problema central; preço, prazo e concorrência são hipóteses alternativas. | Design Thinking p. 1; Customer Discovery pp. 1–4 |
| 6 | Tempo e resultado da venda | Vendas B2B podem ter ciclo longo. Estabelecemos piloto planejado de 30–45 dias; não confundimos prazo do piloto com duração medida de uma venda. | Customer Discovery p. 4; Monetização p. 1 |
| 7 | Soluções já tentadas | A pesquisa descreve indicações, contatos próximos, propostas comerciais e provas de conceito; nosso fluxo formaliza a demanda e avaliação. Não atribuímos tentativas individuais. | Customer Discovery pp. 3–4; Design Thinking p. 1 |
| 8 | Frequência e prioridade | Priorizamos credibilidade e acesso a clientes. Os dados secundários sustentam investigação; não temos frequência amostral medida nas entrevistas. | Customer Discovery pp. 1, 3–4 |
| 9 | Critérios do investidor | Nosso produto oferece consulta discreta de perfis, avaliações e entregas; a pesquisa aponta demanda real, tração e diferenciação. | Customer Discovery p. 4; Pitch p. 3 |
| 10 | Job funcional | Ajudamos a startup a demonstrar que sua solução funciona, com evidências de entregas e avaliações. | JTBD p. 3 |
| 11 | Job emocional | Buscamos reduzir insegurança e aumentar confiança ao apresentar uma solução. | JTBD p. 3 |
| 12 | Job social | Buscamos apoiar a reputação da startup perante clientes e investidores. | JTBD p. 3 |
| 13 | Mudança de comportamento e pagamento | Propomos piloto pago único de R$ 19,90 e continuidade opcional de R$ 34,90/mês. A disposição efetiva a pagar não foi comprovada; não contamos aceite como pagamento. | Monetização pp. 1–2; KPI/OKR p. 1 |
| 14 | Outros pontos e contatos | Incluímos o contratante PF/PJ e a avaliação do investidor como partes essenciais; recomendamos ampliar a amostra para contratantes e startups. | Pitch p. 3; Lean Canvas; Customer Discovery p. 3 |

#### Perspectiva do investidor — síntese do produto
| Pergunta de validação | Nossa resposta |
|---|---|
| Como avaliar uma oportunidade? | Consultar histórico público, entregas e avaliações, considerando a fase de validação e os critérios de cada oportunidade. |
| Como preservar a discrição? | Perfil de investidor sem exposição pública; autenticação e acesso conforme papéis. Privacidade não significa anonimato perante o sistema. |
| Como diferenciar resultados de promessas? | Usar resultados de entregas e avaliação do contratante; não certificar retorno, economia, faturamento ou investimento. |
| Como ocorre o investimento? | A negociação e o acordo são externos ao MVP; o modelo proposto de divisão 50/50 depende de contrato e avaliação jurídica. |
| Como selecionar startups? | Vitrine, informações públicas e ranking heurístico; ML permanece em evolução. |

#### Decisão de produto
Mantemos o fluxo demanda–proposta–entrega–avaliação, a visibilidade seletiva dos perfis e a proposta de monetização conforme BMC/Lean Canvas. Nossa documentação responde aos tópicos investigados. A confirmação de duas entrevistas não prova, por si só, testes de usabilidade com participantes, validação estatística, pagamento ou aceite formal. Preservamos a distinção entre pesquisa, entrevista informada, hipótese e execução técnica.

### Nosso plano de negócio — complemento acadêmico

> Fonte interna: `documentacao/edicao_3.1/02_Plano_de_negocio.md`. Conteúdo consolidado de planejamento e defesa. Datas e estados de execução referem-se à revisão de origem; os resultados vigentes estão na seção 1. Projeções de mercado não são receitas observadas.

Edição 3.1 | 01/12/2026 | Equipe StarUp | Proposta para revisão e defesa

#### Resumo executivo e one-page
Identificamos a dificuldade de startups em fase de validação obterem primeiras contratações e referências. Buscamos aproximar startups com soluções prontas, contratantes com necessidades concretas e investidores que desejam consultar resultados públicos sem expor sua identidade aos demais usuários. Desenvolvemos um MVP web que permite demandas, propostas, entregas e avaliações; o ranqueamento atual é heurístico. Planejamos cobrar por pilotos e continuidade, mas o gateway e as assinaturas não são funcionalidades comprovadas. A confirmação do valor comercial depende de pesquisa primária e transações reais.

#### Tendências, oportunidades e concorrência
Segundo o Porto Digital [F1], em 2025 o ecossistema reunia 541 empresas, 24.079 colaboradores e faturava R$ 7,4 bilhões. Usamos esses números para contextualizar o ambiente regional, sem confundir faturamento das empresas com mercado acessível à StarUp. Consultamos o mapeamento da ABStartups [F2] como referência para segmentação; não extrapolamos resultados sem denominador e método.

| Alternativa | Categoria | Comparação proposta |
|---|---|---|
| 100 Open Startups [F3] | Direta parcial | Conecta empresas e startups e registra relações de inovação aberta; nosso recorte privilegia pilotos de baixo custo, demandas e avaliações; vantagem ainda não demonstrada |
| 3i Aceleradora [F4] | Direta parcial | Propõe conexão entre startups, empresas e fundos; precisamos testar se nosso fluxo de validação atende segmentos diferentes |
| Eventos, redes e indicações | Indireta/substituto | Facilitam conexões, mas a continuidade e o registro de resultados dependem do processo utilizado |
| Não consumo | Alternativa comportamental | Empresa adia adoção ou resolve internamente; medir frequência nas entrevistas |

Nosso cartão de tendência: expansão da inovação aberta; causa a testar: dificuldade de confiança e acesso a clientes; oportunidade: pilotos com entrega e avaliação registradas; evidência externa: F1–F4; evidência primária: ainda não comprovada. Nossa matriz de oportunidades é uma priorização proposta: validação comercial (impacto 5, viabilidade 4, produto 20); descoberta por compatibilidade (4,4,16); intermediação financeira (3,1,3), escala 1–5, não são dados coletados.

#### VPC e Oceano Azul
Startup: job conquistar clientes; dor falta de histórico e caixa; ganho referências verificáveis pelo contratante; alívio: proposta e piloto de escopo definido. Contratante: job resolver problema com menor risco; dor dificuldade de comparação; ganho testar antes de continuar; alívio: perfis, propostas e avaliação. Investidor: job pesquisar oportunidades; dor pouca informação e exposição; ganho histórico público; alívio: consulta discreta. Não prometemos auditoria financeira ou retorno.
Nossa estratégia proposta de Oceano Azul: eliminar exigência de taxa de entrada; reduzir custo inicial e complexidade de busca; elevar transparência de entregas e avaliações; criar fluxo integrado de validação comercial e consulta de histórico. Não afirmamos ausência de concorrentes ou superioridade comprovada.

#### Dimensionamento e premissas
Usamos abordagem bottom-up: TAM = número de contratantes nacionais elegíveis × testes anuais por contratante × receita unitária StarUp, acrescido da receita de continuidade sem dupla contagem. SAM = mesma fórmula para contratantes que podemos atender geográfica e operacionalmente. SOM = volume efetivamente captável com capacidade de aquisição, conversão e suporte. Ainda não temos contagem de empresas elegíveis nem frequência de compra observada. Como ilustração (não estimativa estatística), 541 empresas × 1 piloto anual × R$ 7,99 = R$ 4.322,59 em receita anual de intermediação de pilotos; isso não é TAM, SAM nem previsão, pois nem todas as 541 empresas são contratantes elegíveis. Validaremos universo com mapeamento de segmentos, entrevistas, registros de demanda e taxas reais de conversão.

#### GTM, jornada e crescimento
Iniciamos pela hipótese de atendimento a empresas do Recife com problema definido e startups com solução pronta. Aquisição: contato direto, eventos e instituições de ensino; sem alegar parceria formal. Ativação: publicar primeira demanda ou proposta qualificada. Retenção: nova contratação ou continuidade consentida. Receita: pagamento confirmado; indicação: convite voluntário com consentimento. Nossa jornada: descoberta → cadastro → demanda/proposta → aceite → entrega → avaliação → decisão de continuidade. Investigaremos abandono por etapa.

| AARRR | Métrica proposta | Fonte |
|---|---|---|
| Acquisition | cadastros qualificados / visitantes elegíveis | analytics minimizado e cadastro |
| Activation | empresas com primeira demanda / empresas cadastradas | banco |
| Retention | empresas da coorte com nova demanda ou assinatura em 30 dias / coorte | banco e registro financeiro |
| Referral | novos cadastros atribuídos a indicação / cadastros | código de indicação autorizado |
| Revenue | participação confirmada menos custos variáveis | registro financeiro conciliado |

North Star proposta: número de entregas de soluções aceitas e avaliadas por contratantes únicos no mês (contar cada entrega uma vez; não equivale a pagamento). Guardrails: denúncias, entregas atrasadas, concentração e cancelamento. KPI de monetização: pedidos com pelo menos um teste pago / pedidos publicados ×100; objetivo proposto de 10 dos primeiros 20 pedidos, por pelo menos cinco empresas, sem declarar alcançado. Experimentos: testar mensagem de confiança versus mensagem de preço, com público comparável, medir ativação e denúncias, definir janela antes do início; não coletar dados sensíveis desnecessários.

#### Modelo financeiro e financiamento
Preservamos os valores aprovados na documentação original: piloto R$ 19,90 por 30–45 dias, R$ 7,99 StarUp e R$ 11,91 startup; continuidade R$ 34,90, R$ 8,73 StarUp e R$ 26,17 startup pelo arredondamento em centavos. Consideramos a divisão de investimento 50/50 hipótese separada, não equity e não receita projetada; exige análise jurídica e econômica antes de execução. A CVM regula ofertas públicas de investimento participativo e plataformas registradas [F5]. Não oferecemos captação pública nem movimentamos dinheiro no MVP.

| Cenário mensal ilustrativo | Pilotos pagos | Assinaturas ativas | Receita StarUp bruta | Custos variáveis hipotéticos (10%) | Custos fixos hipotéticos | Resultado ilustrativo |
|---|---:|---:|---:|---:|---:|---:|
| Conservador | 20 | 5 | R$ 203,45 | R$ 20,35 | R$ 300,00 | -R$ 116,90 |
| Base | 50 | 20 | R$ 574,10 | R$ 57,41 | R$ 300,00 | R$ 216,69 |
| Expansão | 100 | 60 | R$ 1.322,80 | R$ 132,28 | R$ 600,00 | R$ 590,52 |

Os custos são hipóteses de simulação, não cotações ou despesas reais. Não incluímos salários, investimentos, impostos específicos ou estornos isoladamente; a taxa agregada de 10% é apenas sensibilidade. A margem de contribuição = receita menos custo variável; conforme metodologia Sebrae [F6], ponto de equilíbrio em receita = fixos / índice de margem. Com fixos R$ 300 e margem hipotética 90%, equilíbrio R$ 333,34. Só com pilotos: ceil(300/(7,99×0,9)) = 42 pilotos; só assinaturas: 39. A viabilidade depende da capacidade operacional e dos custos reais. Priorizamos bootstrapping, recursos próprios limitados e editais elegíveis; investimento externo apenas após tração e revisão jurídica. Não afirmamos captação ou parceria.

#### Referências pesquisadas em 01/12/2026
F1 Porto Digital — balanço 2025: https://portodigital.org/noticia/porto-digital-cresce-19-e-ultrapassa-24-mil-colaboradores/

F2 ABStartups — mapeamento 2025: https://abstartups.com.br/mapeamento-do-ecossistema-brasileiro-de-startups/

F3 100 Open Startups — ranking e metodologia: https://www.openstartups.net/site/ranking/sobre.html

F4 3i Aceleradora — página institucional: https://3iii.com.br/

F5 CVM — Resolução 88: https://conteudo.cvm.gov.br/legislacao/resolucoes/resol088.html ; plataformas registradas: https://www.gov.br/cvm/pt-br/assuntos/regulados/consultas-por-participante/crowdfunding/plataformas-registradas-1

F6 Sebrae — cálculo do ponto de equilíbrio: https://digital.pi.sebrae.com.br/estudos-de-mercado/planilha-calculo-de-ponto-de-equilibrio

### Nossa estratégia de pesquisa e validação

> Fonte interna: `documentacao/edicao_3.1/03_Validacao_e_evidencias.md`. Conteúdo consolidado de planejamento e defesa. Datas e estados de execução referem-se à revisão de origem; os resultados vigentes estão na seção 1. Projeções de mercado não são receitas observadas.

Edição 3.1 | 01/12/2026 | Equipe StarUp | Protocolo, não relatório de testes executados

A pesquisa Customer Discovery recebida informa na p. 4 que os achados vieram de fontes secundárias, não de respostas ao questionário. Preservamos a distinção entre hipótese, fato externo e evidência primária. Não reproduzimos entrevistas fictícias nem confundimos teste automatizado com teste de usabilidade.

#### Hipóteses críticas e backlog ICE
Priorização proposta (impacto, confiança e facilidade de 1 a 10; média aritmética; confiança reduzida pela ausência de validação primária).

| ID | Hipótese | I/C/E | ICE | Experimento e critério proposto |
|---|---|---|---:|---|
| H1 | Falta de referências impede vendas | 9/5/9 | 7,67 | 5 entrevistas com startups; ≥3 relatam episódio recente e consequência |
| H2 | Empresas consideram piloto de baixo risco | 9/4/8 | 7,00 | 5 empresas; ≥3 identificam demanda concreta e condições de teste |
| H3 | Fluxo é compreensível | 8/5/8 | 7,00 | 5 usuários por perfil quando possível; ≥80% concluem tarefas críticas sem ajuda |
| H4 | Preço gera disposição real de pagar | 9/3/4 | 5,33 | piloto autorizado ou proposta não vinculante; medir pagamento real apenas quando permitido |
| H5 | Avaliações ajudam investidores a decidir | 7/4/6 | 5,67 | 3 investidores; registrar critérios e evidência de uso, sem solicitar investimentos |

Amostra exploratória, não representativa; não generalizaremos a população. Critérios devem ser definidos antes da coleta. Nosso mapa de afinidade provisório agrupa temas de fontes secundárias: confiança e referências; acesso a clientes; risco de contratação; discrição de investidores; continuidade. Reclassificaremos com falas reais e divergências; JTBD atuais estão no documento original.

#### Experimento e teste com usuários
Recrutaremos voluntários do público-alvo, com consentimento informado, identificador pseudônimo e autorização separada para gravação. Não usaremos dados reais de terceiros em ambientes de teste. Moderador lê tarefa, não ensina a interface; observador registra ações e erros. Tarefas: contratante cadastra e publica demanda; startup localiza demanda e envia proposta; contratante escolhe proposta; startup registra entrega; contratante confirma/avalia; investidor consulta perfis públicos; conferir ausência de dados privados. Mediremos conclusão independente, tempo, erros, abandono e satisfação qualitativa. Resultado: não executado nesta revisão. Critérios propostos: ≥80% das tarefas concluídas independentemente, zero exposição indevida, zero bloqueio crítico. Registrar todos os resultados, inclusive negativos. Não cobrar dos participantes nem testar pagamentos reais sem infraestrutura e aprovação.

Ficha mínima: ID do participante; perfil; data; consentimento; versão/commit; ambiente; tarefa; resultado; tempo; erros; observação; evidência autorizada; severidade; decisão; responsável; data de reteste. Síntese: observação → insight → hipótese → decisão → mudança → reteste. Ciclo Construir–Medir–Aprender: disponibilizar versão, medir tarefas, decidir manter/modificar/descartar. Se não houver evidência suficiente, manter hipótese aberta.

#### Auditoria complementar
Usaremos OWASP ASVS para selecionar controles de sessão, autorização, validação e proteção de dados: https://owasp.org/projects/ASVS. Usaremos WCAG 2.2 AA como alvo de acessibilidade, sem afirmar conformidade antes da auditoria: https://www.w3.org/TR/wcag/. Verificaremos navegação por teclado, foco, contraste, nomes acessíveis, mensagens de erro e leitura por tecnologia assistiva. Consultamos a LGPD (Lei 13.709/2018: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) e guia ANPD (https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-sobre-seguranca-da-informacao-para-agentes-de-tratamento-de-pequeno-porte). Aplicaremos minimização, acesso restrito, retenção justificada e eliminação; papéis institucionais e política dependem de aprovação. Referências consultadas em 01/12/2026.

#### Registro de evidências
O histórico 2.0 e as verificações 3.0 permanecem separados. Não repetimos testes do backend ou produção nesta revisão exclusivamente documental. Evidências de entrevistas, testes de usuários, avaliação individual, feedback, custos efetivos e histórico Trello ainda precisam ser fornecidas ou produzidas de forma autêntica.

### Nosso dimensionamento de mercado e viabilidade financeira

> Fonte interna: `documentacao/edicao_3.2/01_Mercado_TAM_SAM_SOM_e_financas.md`. Conteúdo consolidado de planejamento e defesa. Datas e estados de execução referem-se à revisão de origem; os resultados vigentes estão na seção 1. Projeções de mercado não são receitas observadas.

Edição 3.2 | 01/12/2026 | Equipe StarUp | Proposta de planejamento, sujeita à revisão coletiva.

#### Mercado e metodologia
Adotamos uma estimativa bottom-up pela oferta de startups, pois ainda não dispomos de um universo comprovado de contratantes elegíveis. Segundo o Sebrae Startups Report Brasil 2025, havia 22.869 startups mapeadas no Brasil, 1.188 em Pernambuco e 640 no Recife. O levantamento nacional indica 37,7% em validação e 50,5% B2B (ou 73,1% B2B/B2B2C em conjunto); essas são distribuições distintas e não fornecem a interseção entre estágio, segmento e prontidão para testes. Para não confundi-las, adotamos uma hipótese de elegibilidade de 25% em cada geografia, a validar por pesquisa primária. O Porto Digital registrou 541 empresas e R$ 7,4 bilhões de faturamento em 2025, mas não utilizamos esse faturamento como receita potencial da StarUp. Não somamos os universos, pois Recife integra Pernambuco e Pernambuco integra Brasil.

Preservamos nosso modelo do pitch (p. 7): o teste custa R$ 19,90 por 30–45 dias, dos quais R$ 7,99 pertencem à StarUp e R$ 11,91 à startup. A continuidade custa R$ 34,90/mês, com comissão de 25% (R$ 8,73 arredondados em centavos, repasse R$ 26,17). Não cobramos entrada. A divisão 50/50 de investimentos permanece hipótese condicionada a análise jurídica e comercial; não a incluímos na previsão base. O gateway, a recorrência e o split ainda não são funções homologadas.

Assumimos, para simulação anual, dois pilotos pagos por startup elegível, 30% de conversão de pilotos para continuidade e seis mensalidades pagas em média por conversão dentro do horizonte analisado. A média de seis mensalidades no primeiro ano depende da data das contratações e da retenção; não é resultado observado. Receita anual média de comissão por startup = 2 × 7,99 + 2 × 0,30 × 6 × 8,73 = R$ 47,408. Volume bruto anual transacionado por startup = 2 × 19,90 + 2 × 0,30 × 6 × 34,90 = R$ 165,44. Não somamos receita da startup à comissão da plataforma.

| Recorte | Base mapeada | Elegíveis (estimativa) | Receita anual StarUp estimada |
|---|---:|---:|---:|
| TAM — Brasil | 22.869 | 5.717,25 (valor esperado) | R$ 271.043,39 |
| SAM — Pernambuco | 1.188 | 297 | R$ 14.080,18 |
| Recorte inicial Recife (subconjunto do SAM) | 640 | 160 | R$ 7.585,28 |
| SOM — meta inicial de 30 startups efetivamente transacionando | 30 | 30 | R$ 1.422,24 |
| Cenário de expansão para 60 startups transacionando | 60 | 60 | R$ 2.844,48 |

Nosso SOM de 30 startups implica 60 pilotos, 18 conversões esperadas e 108 mensalidades no ano. Representa cerca de 10,1% do SAM elegível e requer aquisição de contratantes suficientes para efetivar esses pilotos. O TAM sem filtro de elegibilidade seria R$ 1.084.173,55, um teto teórico no cenário, e não uma estimativa de mercado observada. Se elegibilidade variar de 10% a 40%, o TAM varia de R$ 108.417,36 a R$ 433.669,42 e o SAM de R$ 5.632,07 a R$ 22.528,28, mantidas as demais hipóteses. Não afirmamos que o SOM será atingido. Validaremos taxa de elegibilidade, frequência de compra, conversão e duração, e recalcularemos a partir das coortes reais.

#### Infraestrutura e orçamento
Consultamos preços públicos de referência. Não recebemos faturas nem extratos dos provedores; portanto, este é orçamento previsto, não gasto já realizado. Para planejamento, usamos US$ 1 = R$ 5,50 como premissa (não cotação atual), sem IOF/câmbio efetivo; a reserva cobre parte da variação e consumo. A configuração mínima de referência tem apenas um assento pago Vercel e um workspace Render sem mensalidade adicional, se permitido pelos limites de colaboração e condições aplicáveis.

| Item mensal | Base de cálculo | Estimativa |
|---|---|---:|
| Frontend comercial Vercel Pro | US$ 20, um assento | R$ 110,00 |
| Backend Render Starter + PostgreSQL Basic | US$ 13, referência do fornecedor | R$ 71,50 |
| Armazenamento de banco e disco | 5 GB × US$ 0,30 + 2 GB × US$ 0,25 | R$ 11,00 |
| Domínio .br | R$ 40 por ano / 12 | R$ 3,33 |
| Redis/Key Value | Reserva de orçamento, não cotação | R$ 55,00 |
| Worker de notificações | Referência US$ 7 | R$ 38,50 |
| Reserva para tráfego, backup, e-mail, variação | Estimativa complementar | R$ 60,67 |
| Total técnico mensal | | R$ 350,00 |
| Marketing experimental | Limite planejado | R$ 200,00 |
| Contabilidade/administrativo | Reserva, obter orçamento | R$ 200,00 |
| Manutenção e suporte | Reserva, não remuneração integral | R$ 300,00 |
| Total operacional mensal | | R$ 1.050,00 |

Anualizamos o orçamento técnico em R$ 4.200 e o operacional em R$ 12.600. O custo de domínio é pago anualmente; não duplicamos sua despesa. Se todos os seis precisarem de assentos Vercel pagos, provisionamos mais US$ 100/mês (R$ 550) antes de extras; caso Render Pro seja necessário, provisionamos mais US$ 25/mês (R$ 137,50). Não incluímos salários integrais, computadores, constituição jurídica, serviços jurídicos, custos específicos de contabilidade, marketing além da reserva ou investimentos de expansão. A operação acadêmica pode utilizar recursos gratuitos/localmente dentro das regras de uso, mas Vercel Hobby é não comercial e Postgres gratuito Render expira em 30 dias. Não o adotamos como banco permanente. Armazenamento de anexos, backup, e-mail, capacidade de instância e tráfego deverão ser revisados após teste de carga. Os valores não confirmam os planos atualmente contratados.

#### Margem e ponto de equilíbrio
Simulamos metade dos pagamentos via Pix (0,99%) e metade via cartão com recebimento imediato (4,99%): taxa média de 2,99% sobre o valor bruto, assumindo que a StarUp absorve toda a taxa. A tarifa real de split/recorrência deve ser confirmada com o prestador. Adotamos provisão tributária ilustrativa de 6% sobre a comissão da StarUp, não uma alíquota legal determinada. Não incluímos estornos, inadimplência ou CAC variável; monitoraremos separadamente.

Margem de contribuição por piloto = 7,99 − (19,90 × 2,99%) − (7,99 × 6%) = R$ 6,91559. Por mensalidade = 8,73 − (34,90 × 2,99%) − (8,73 × 6%) = R$ 7,16269. Arredondamos apenas para apresentação; as conciliações reais exigem cálculo por transação.

| Cenário mensal | Pilotos pagos | Mensalidades pagas | Comissão bruta | Margem de contribuição | Resultado após R$ 350 | Resultado após R$ 1.050 |
|---|---:|---:|---:|---:|---:|---:|
| Conservador | 20 | 5 | R$ 203,45 | R$ 174,13 | −R$ 175,87 | −R$ 875,87 |
| Base | 50 | 20 | R$ 574,10 | R$ 489,03 | R$ 139,03 | −R$ 560,97 |
| Expansão | 100 | 60 | R$ 1.322,80 | R$ 1.121,32 | R$ 771,32 | R$ 71,32 |

Para cobrir apenas os R$ 350 técnicos: 51 pilotos/mês ou 49 mensalidades/mês; para cobrir R$ 1.050 operacionais: 152 pilotos ou 147 mensalidades. Na combinação, usamos 6,91559 × pilotos + 7,16269 × mensalidades ≥ custo fixo. O SOM inicial não cobre sequer o orçamento técnico anual, mesmo antes de taxas; nosso modelo exige validar maior frequência, retenção, escala, preço ou custos. Não afirmamos viabilidade comprovada. Priorizamos pilotos com infraestrutura controlada, teste de disposição a pagar e revisão mensal. Reservamos três meses operacionais (R$ 3.150), além de eventuais gastos iniciais e contingências não incluídos.

#### Fontes (consultadas em 01/12/2026)
- Sebrae, dados de 2025, atualização 02/10/2026: https://pe.agenciasebrae.com.br/dados/pernambuco-lidera-crescimento-de-startups-no-brasil/
- Porto Digital, dados 2025: https://portodigital.org/sobre-o-porto-digital/
- Vercel: https://vercel.com/pricing e https://vercel.com/docs/plans/hobby
- Render: https://render.com/articles/how-much-does-cloud-application-hosting-cost-for-small-businesses e https://render.com/pricing e https://render.com/docs/free
- NIC.br, domínio: https://www.nic.br/noticia/na-midia/br-chega-a-6-milhoes-de-dominios-com-crescimento-recorde-em-2026/
- Mercado Pago: https://www.mercadopago.com.br/ferramentas-para-vender/check-out (consultar tarifário efetivo antes de contratar).
- Nosso pitch, p. 7; BMC, Lean Canvas e modelo de monetização originais (guarda privada em academico/).

### Nossa gestão, identidade visual e evidências do pitch

> Fonte interna: `documentacao/edicao_3.2/02_Gestao_Trello_pitch_e_identidade.md`. Conteúdo consolidado de planejamento e defesa. Datas e estados de execução referem-se à revisão de origem; os resultados vigentes estão na seção 1. Projeções de mercado não são receitas observadas.

Edição 3.2 | 01/12/2026 | Equipe StarUp | Minuta de consolidação.

#### Histórico e quadro de trabalho
Preservamos o quadro original NEXORA – PI como registro histórico da StarUp. A exportação de 01/12/2026 registra última atividade em 03/11/2026 às 21:00:57 (Recife), correspondente a 04/11/2026 UTC. Não presumimos que o quadro reflita a entrega atual. O original contém dados pessoais e está em guarda privada. O indicador de conclusão é o campo dueComplete e não comprova teste, aprovação ou entrega. Excluímos listas arquivadas da contagem de cartões ativos, mesmo se seus cartões não estão individualmente arquivados.

Encontramos 144 cartões, 410 ações, 6 membros registrados e 12 listas abertas. Temos 124 cartões em listas abertas não arquivados individualmente, 84 marcados como concluídos, 40 sem marcação, 8 cartões arquivados individualmente e 12 não arquivados em listas fechadas.

| Lista aberta | Cartões | Marcados concluídos |
|---|---:|---:|
| CORES POR NIVEL DE URGENCIA | 3 | 0 |
| ENTREGAS | 2 | 1 |
| PLANEJAMENTO | 35 | 6 |
| FRONTEND | 17 | 17 |
| BACKEND | 14 | 13 |
| BANCO | 11 | 11 |
| MATCHMAKING | 8 | 8 |
| DASHBOARD | 7 | 7 |
| NEGOCIO | 8 | 8 |
| GOVERNANÇA / LGPD | 7 | 7 |
| SLIDES DE APRESENTAÇÕES | 9 | 6 |
| LINKS | 3 | 0 |

#### Papéis conforme nosso pitch, p. 10
| Integrante | Papel declarado |
|---|---|
| João Pedro | CTO / líder técnico |
| Victor Torres | Desenvolvedor frontend |
| Luís Augusto | Desenvolvedor backend |
| Marlio Ramos | Líder de documentação |
| Guilherme Ramos | Líder de UX/UI e Desenvolvedor Backend |
| Giseli Felix | Apresentação, Apoio Geral, Figma e Documentação |

A composição vigente é a dos seis integrantes confirmados. Os registros de gestão históricos não determinam a composição atual nem comprovam contribuições individuais. Ações de Trello não equivalem a horas trabalhadas nem qualidade individual. Usaremos commits, cartões, arquivos e aceite da equipe para corroborar as contribuições.

#### Protótipo e apresentação
As referências ao protótipo e à apresentação estão sob guarda privada da equipe. Recebemos o PDF do pitch (11 páginas) e a captura geral do Figma. Identificamos identidade visual amarela, branca e escura, marca estilizada StarUP e símbolo de estrela. Precisamos dos frames exportados para revisão de contraste, componentes e fluxos. O protótipo histórico inclui pipeline, conversa e data room; não declaramos esses fluxos implementados. Na p. 6 do pitch, o ML está em desenvolvimento; na p. 9, monetização é etapa futura (3–6 meses), coerente com o escopo documentado. O slide 3 menciona dados auditados e contato: não afirmamos auditoria independente ou contato interno ativo. A identidade textual oficial é StarUp; preservamos o desenho da marca.

#### Encerramento
Nosso backlog de homologação inclui evidências de pesquisa de campo e testes com usuários, critérios de aceite de cada jornada, regressão PostgreSQL, segurança, acessibilidade, validação de deploy e aprovação formal de escopo. A publicação do repositório deve ser privada até revisão de dados, autoria e autorização. O pitch original contém fotografias e identificação da equipe; fica na pasta academico/ excluída do Git por padrão. Não publicaremos o JSON bruto do Trello. Nenhum novo teste técnico ou aceite foi executado nesta revisão.

### Nossa gestão, entrega e defesa

> Fonte interna: `documentacao/edicao_3.1/04_Gestao_roadmap_e_defesa.md`. Conteúdo consolidado de planejamento e defesa. Datas e estados de execução referem-se à revisão de origem; os resultados vigentes estão na seção 1. Projeções de mercado não são receitas observadas.

Edição 3.1 | 01/12/2026 | Equipe StarUp | Minuta

#### Referências de projeto
- Trello histórico Nexora PI (nome do projeto alterado para StarUp): [referência privada sob guarda da equipe]
- Figma: [referência privada sob guarda da equipe]
- Canva: [referência privada sob guarda da equipe]
- Aplicação informada: https://starup-frontend.vercel.app/
- Backend: https://github.com/starup-pi/starup-backend ; frontend: https://github.com/starup-pi/starup-frontend

Recebemos os links de Trello, Figma e Canva, não a comprovação integral do conteúdo. Registraremos cartões, listas, responsáveis, datas, evidências, estados e anexos após acesso autorizado à exportação do quadro. Não transformaremos planejamento em histórico de execução. Removeremos emails, IDs pessoais e comentários privados do material público; conservaremos originais restritos.

#### Roadmap proposto de 90 dias após a entrega
| Intervalo | Meta | Critério de saída |
|---|---|---|
| Dias 1–30 | Homologar MVP, auditar acesso, testar usuários e definir escopo docente | Testes críticos com evidência, triagem dos bloqueios, política revisada |
| Dias 31–60 | Validar aderência comercial, melhorar UX e registrar métricas | Coortes e tarefas com registros reais; decisão documentada sobre preço |
| Dias 61–90 | Preparar cobrança e recomendação futura, se autorizadas | Análise regulatória, modelo de dados, testes de idempotência, dataset legítimo e avaliação offline; não ativar sem gates |

#### Defesa acadêmica
Na demonstração, mostramos o problema e a evidência disponível, o fluxo de três perfis, uma demanda, uma proposta, entrega e avaliação, o matchmaking determinístico e seus limites, modelo de negócio planejado, cenários financeiros, riscos e roadmap. Usamos contas de teste sem dados pessoais reais. Reservamos explicação sobre mentores fora do recorte atual e condição de aceite pelos professores. Mostramos os commits de origem, correções da edição 3.0, resultados de teste e pendências sem afirmar que a plataforma está pronta para captação financeira.

Conforme o plano de André, 01/12 é a versão preliminar, 15/12 a apresentação final, 22/12 o retorno e encerramento (bloco complementar sujeito à validação da coordenação). Geraldo apresenta critérios de presença, desempenho individual, avaliação 360 e avaliação do Porto Digital. Para cada integrante, coletaremos nome, papel confirmado, cartão/commit/entrega, contribuição concreta e autoavaliação individual. Não atribuiremos funções definitivas sem confirmação. Manteremos o portfólio acadêmico e os arquivos individuais privados até revisão e autorização.

#### Controle de encerramento
Antes do push, revisamos segredos e dados pessoais, executamos o guia Git, conferimos o manifesto, confirmamos a branch, revisamos o diff e registramos o commit. A versão 3.1 é complemento documental, não homologação integral. A publicação, o aceite formal, a avaliação acadêmica, as evidências de pesquisa primária, as validações operacionais e a conferência de participação individual continuam abertas.

### Canvas consolidado em nove blocos

| Bloco | Nosso modelo |
|---|---|
| Segmentos | Startups em validação, contratantes PF/PJ, investidores; cobrança inicial focada em empresas |
| Valor | Pilotos acessíveis e avaliação de entrega; comparação de soluções; consulta pública discreta |
| Canais | PWA, contato direto, redes, eventos e instituições; parcerias propostas, não presumidas |
| Relacionamento | Conta por papel, demandas/propostas, entrega, avaliação, suporte |
| Receita planejada | R$ 19,90/piloto de 30–45 dias (R$ 7,99/R$ 11,91); R$ 34,90/mês opcional (25%, R$ 8,73 após arredondamento); divisão de aporte 50/50 proposta e condicionada |
| Recursos | PWA, Django/DRF, PostgreSQL, equipe, hospedagem, histórico e regras de matching |
| Atividades | Desenvolver, manter, captar participantes, registrar entregas, medir indicadores e proteger dados |
| Parcerias | Ecossistema de inovação, instituições, redes de investidores; fornecedores técnicos não equivalem a parcerias formais |
| Custos | Hospedagem, dados, suporte, manutenção, divulgação, taxas e tributos estimados |

### Lean Canvas

| Bloco | Síntese |
|---|---|
| Problema | Falta de referências comerciais, dificuldade de comparação e baixa visibilidade |
| Segmentos | Startups prontas para testar, contratantes com demanda concreta, investidores |
| Proposta única | Aproximar necessidade e solução com piloto, entrega e avaliação registradas |
| Solução | Vitrine, demandas, propostas, aceite, entrega, avaliação e consulta pública |
| Canais | Prospecção, redes, eventos, web e ecossistema regional |
| Receita | Modelo híbrido planejado de piloto, continuidade e eventual acordo de aporte |
| Custos | Infraestrutura, suporte, divulgação, manutenção e taxas |
| Métricas | Conversão pedido→teste pago, entregas no prazo, satisfação, continuidade e churn |
| Diferencial | Fluxo integrado e registro de histórico; vantagem de difícil imitação ainda não comprovada |

### KPI/OKR e critério de medição

A atividade individual de KPI/OKR apresentada por Giseli Felix mede pedidos que viram testes pagos: pedidos com ao menos um pagamento confirmado ÷ pedidos publicados × 100. Meta: 10 dos primeiros 20 pedidos (50%), por ao menos cinco empresas distintas. Aceite não é pagamento. Enquanto não houver gateway homologado, a comprovação depende de controle financeiro externo. Indicador de qualidade da oferta: startups com solução pronta ÷ cadastradas × 100; definir meta após primeira linha de base. Acompanhar MRR, CAC, churn, retenção, conversão e margem sem atribuir valores inexistentes. O North Star e os KRs propostos estão no plano de negócio e dossiê desta seção.
