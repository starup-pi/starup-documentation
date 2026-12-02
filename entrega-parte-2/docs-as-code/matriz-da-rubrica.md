---
document_id: "DOC-PI-05-STARUP-61B728EA2CDD"
title: "Matriz de rastreabilidade da rubrica — 60 requisitos"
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

# Matriz de rastreabilidade da rubrica — 60 requisitos

[← Especificação](README.md) · [CSV](rastreabilidade.csv) · [JSON](requisitos-rubrica.json) · [Plano de casos](casos-de-teste.md) · [Vínculos técnicos](vinculos-tecnicos.md) · [Índice das evidências](../qualidade/indice-de-evidencias.md)

Mapeamos cada item explícito da rubrica (60 itens, 10 critérios, 100% dos pesos). ATENDIDO_DOCUMENTAL = há documento ou evidência para o escopo descrito; PARCIAL = falta parte do requisito ou validação atual; NAO_COMPROVADO = não há evidência direta suficiente. Nenhum estado constitui nota acadêmica, homologação global ou nova execução.

| Estado | Itens |
| --- | ---: |
| ATENDIDO_DOCUMENTAL | 31 |
| PARCIAL | 21 |
| NAO_COMPROVADO | 8 |

## CR-01 — Cadastros, autenticação e perfis (5%)

| ID | Requisito | Aceitação | Estado | Evidência / limite |
| --- | --- | --- | --- | --- | --- |
| RUB-01-01 | Cadastro, login, logout e autenticação de usuários | Cadastrar cada papel, entrar e sair; rejeitar credenciais inválidas e sessão encerrada. | ATENDIDO_DOCUMENTAL | [03-engenharia-requisitos](../../docs/03-engenharia-requisitos/README.md) · CT-01, CT-06; EV-34, EV-35. Sessões locais e registro histórico; não reteste externo. |
| RUB-01-02 | Gerenciamento de perfis de startups, investidores e administradores | Consultar e editar campos permitidos por papel; administrador autorizado gerencia perfis. | PARCIAL | [03-engenharia-requisitos](../../docs/03-engenharia-requisitos/README.md) · CT-01, CT-04; EV-34. Papéis CLIENT, STARTUP, INVESTOR e Django Admin; gestão integral de investidores/admin não demonstrada. |
| RUB-01-03 | Cadastro de segmentos, estágio, localização e investimento pretendido | Persistir e recuperar os quatro campos em perfil de startup. | PARCIAL | [03-engenharia-requisitos](../../docs/03-engenharia-requisitos/README.md) · CT-01; EV-34. Categoria/perfil existem; estágio, localização e capital pretendido não demonstrados integralmente. |
| RUB-01-04 | Registro de interesses, teses e faixas de investimento | Investidor registra tese, interesses e faixa; valores persistem após nova sessão. | NAO_COMPROVADO | [03-engenharia-requisitos](../../docs/03-engenharia-requisitos/README.md) · CT-MATCH-01. Sem evidência direta dos campos de tese e faixa. |
| RUB-01-05 | Persistência e atualização das informações | Salvar dados permitidos, reler após nova sessão e rejeitar alterações proibidas. | ATENDIDO_DOCUMENTAL | [03-engenharia-requisitos](../../docs/03-engenharia-requisitos/README.md) · CT-01, CT-03, CT-06; EV-34. Persistência PostgreSQL local; escopo de campos existentes. |

## CR-02 — Backend / API REST / Banco de Dados (10%)

| ID | Requisito | Aceitação | Estado | Evidência / limite |
| --- | --- | --- | --- | --- | --- |
| RUB-02-01 | API REST funcional, documentada e integrada ao frontend | Executar requisições válidas pela interface e conferir status e contrato. | ATENDIDO_DOCUMENTAL | [09-fullstack-apis-integracoes](../../docs/09-fullstack-apis-integracoes/README.md) · CT-06; EV-34, EV-35. Contrato baseline e suítes locais; deploy atual não retestado. |
| RUB-02-02 | Organização de rotas, controllers, services e demais camadas | Localizar URL, view, serializer, service, selector e model pertinentes. | ATENDIDO_DOCUMENTAL | [09-fullstack-apis-integracoes](../../docs/09-fullstack-apis-integracoes/README.md) · EV-34. Django usa views em vez de controllers nominais; organização documentada. |
| RUB-02-03 | Modelagem, persistência e integridade dos dados | Conferir PK/FK, unicidade, avaliação válida e transações concorrentes. | ATENDIDO_DOCUMENTAL | [09-fullstack-apis-integracoes](../../docs/09-fullstack-apis-integracoes/README.md) · CT-03, CT-06; EV-34. PostgreSQL local e constraints da baseline. |
| RUB-02-04 | Implementação das regras de matchmaking e conexões | Calcular ranking e criar conexão autorizada entre startup e investidor. | PARCIAL | [09-fullstack-apis-integracoes](../../docs/09-fullstack-apis-integracoes/README.md) · CT-05, CT-MATCH-01; EV-34. Matching por demanda/tração comprovado; conexão bilateral não comprovada. |
| RUB-02-05 | Tratamento de erros, autenticação e proteção das operações | Rejeitar acesso anônimo, payload inválido e operação de terceiro. | ATENDIDO_DOCUMENTAL | [09-fullstack-apis-integracoes](../../docs/09-fullstack-apis-integracoes/README.md) · CT-04, CT-06; EV-34. Escopo das rotas existentes; não auditoria de segurança completa. |

## CR-03 — PWA, frontend e responsividade (10%)

| ID | Requisito | Aceitação | Estado | Evidência / limite |
| --- | --- | --- | --- | --- | --- |
| RUB-03-01 | Aplicação web responsiva e funcional | Executar fluxo principal em desktop e móvel sem perda de função. | ATENDIDO_DOCUMENTAL | [05-ux-ui-acessibilidade](../../docs/05-ux-ui-acessibilidade/README.md) · CT-02, CT-07, CT-08; EV-21 a EV-29, EV-35. Histórico de dispositivos e suíte local; não reteste atual em browser real. |
| RUB-03-02 | Componentização, organização e navegação entre telas | Navegar pelos fluxos; reutilizar funções e elementos sem estado inconsistente. | ATENDIDO_DOCUMENTAL | [05-ux-ui-acessibilidade](../../docs/05-ux-ui-acessibilidade/README.md) · CT-07; EV-35. HTML/CSS/JS puro, roteamento por hash e funções de renderização. |
| RUB-03-03 | Interfaces para startups, investidores e administradores | Cada papel acessa sua interface; operações administrativas restritas. | PARCIAL | [05-ux-ui-acessibilidade](../../docs/05-ux-ui-acessibilidade/README.md) · CT-01, CT-04; EV-18 a EV-20. Interfaces dos três papéis de negócio; Django Admin distinto de painel SaaS. |
| RUB-03-04 | Utilização adequada de estados, hooks e boas práticas | Verificar estado, atualização de telas e eventos; justificar escolhas da stack. | ATENDIDO_DOCUMENTAL | [05-ux-ui-acessibilidade](../../docs/05-ux-ui-acessibilidade/README.md) · EV-35. Estado JS em memória; hooks de React não se aplicam ao frontend vanilla. |
| RUB-03-05 | Consumo de APIs REST e integração com o backend | Chamar API, tratar JSON/erros e refletir estado no frontend. | ATENDIDO_DOCUMENTAL | [05-ux-ui-acessibilidade](../../docs/05-ux-ui-acessibilidade/README.md) · CT-06; EV-34, EV-35. Integração documentada e casos locais; mocks do frontend não são E2E. |
| RUB-03-06 | Feedback visual, acessibilidade e facilidade de utilização | Verificar mensagens, teclado, contraste, foco e leitor de tela com tarefas. | PARCIAL | [05-ux-ui-acessibilidade](../../docs/05-ux-ui-acessibilidade/README.md) · CT-07; EV-07, EV-33. Evidência histórica parcial; auditoria WCAG e usuários não comprovados. |

## CR-04 — Busca, filtros e descoberta de oportunidades (5%)

| ID | Requisito | Aceitação | Estado | Evidência / limite |
| --- | --- | --- | --- | --- | --- |
| RUB-04-01 | Busca de startups e investidores cadastrados | Buscar ambos os perfis com autorização e respeitar privacidade. | PARCIAL | [09-fullstack-apis-integracoes](../../docs/09-fullstack-apis-integracoes/README.md) · CT-PUB-01 a 09; EV-03, EV-04, EV-18. Busca/vitrine de startups; descoberta de investidores não demonstrada e deve respeitar privacidade. |
| RUB-04-02 | Filtros por segmento, localização, estágio e faixa de investimento | Combinar quatro filtros e verificar resultados persistidos, inclusive vazios. | PARCIAL | [09-fullstack-apis-integracoes](../../docs/09-fullstack-apis-integracoes/README.md) · CT-05; EV-05, EV-11, EV-22. Categoria e filtros existentes; quatro dimensões completas não comprovadas. |
| RUB-04-03 | Consulta e visualização de oportunidades | Abrir lista e detalhes permitidos; ocultar registros privados. | ATENDIDO_DOCUMENTAL | [09-fullstack-apis-integracoes](../../docs/09-fullstack-apis-integracoes/README.md) · CT-04, CT-05; EV-01, EV-06, EV-18 a EV-20. Vitrine, demandas e recomendações históricas. |
| RUB-04-04 | Integração das buscas com informações persistidas | Criar/alterar oportunidade e conferir atualização após consulta ao banco/API. | ATENDIDO_DOCUMENTAL | [09-fullstack-apis-integracoes](../../docs/09-fullstack-apis-integracoes/README.md) · CT-02, CT-05; EV-34. Escopo das buscas existentes e PostgreSQL local. |

## CR-05 — Matchmaking, interesses e conexões (25%)

| ID | Requisito | Aceitação | Estado | Evidência / limite |
| --- | --- | --- | --- | --- | --- |
| RUB-05-01 | Compatibilidade: segmento, estágio, valor pretendido, tese e interesses dos investidores | Comparar perfis controlados variando cada um dos cinco fatores. | PARCIAL | [14-gestao-produto-evolucao](../../docs/14-gestao-produto-evolucao/README.md) · CT-05, CT-MATCH-01; EV-11, EV-34. Categoria e histórico na baseline; demais fatores de investimento não demonstrados. |
| RUB-05-02 | Score: cálculo ou classificação da compatibilidade entre perfis | Calcular score esperado para entradas controladas e comparar com API. | ATENDIDO_DOCUMENTAL | [14-gestao-produto-evolucao](../../docs/14-gestao-produto-evolucao/README.md) · CT-05; EV-02, EV-11, EV-19, EV-34. Score por demanda/tração da baseline, não probabilidade de investimento. |
| RUB-05-03 | Ranking: recomendação de oportunidades ordenadas por compatibilidade | Verificar ordem decrescente, desempate e exclusão de demandas já propostas. | ATENDIDO_DOCUMENTAL | [14-gestao-produto-evolucao](../../docs/14-gestao-produto-evolucao/README.md) · CT-05; EV-11, EV-19, EV-34. Ranking e recomendações da baseline; ML não avaliado especificamente. |
| RUB-05-04 | Interesse: manifestação de interesse entre startups e investidores | Registrar interesse autorizado, persistir e impedir duplicidade indevida. | NAO_COMPROVADO | [14-gestao-produto-evolucao](../../docs/14-gestao-produto-evolucao/README.md) · CT-MATCH-01. Proposta a contratante não equivale a interesse de investidor. |
| RUB-05-05 | Conexões: criação e gerenciamento de matches | Gerar match bilateral conforme regra de consentimento; impedir conexão indevida. | NAO_COMPROVADO | [14-gestao-produto-evolucao](../../docs/14-gestao-produto-evolucao/README.md) · CT-MATCH-01. Não há comprovação de match bilateral de investimento. |
| RUB-05-06 | Acompanhamento: consulta de interesses e conexões realizadas | Consultar histórico e estados de interesses e conexões de cada parte. | NAO_COMPROVADO | [14-gestao-produto-evolucao](../../docs/14-gestao-produto-evolucao/README.md) · CT-MATCH-01. Histórico de proposta não equivale a histórico investidor–startup. |
| RUB-05-07 | Integração: funcionamento entre frontend, backend e banco de dados | Executar fluxo de recomendação e conexão e conferir persistência nos três níveis. | PARCIAL | [14-gestao-produto-evolucao](../../docs/14-gestao-produto-evolucao/README.md) · CT-02, CT-05, CT-MATCH-01; EV-34, EV-35. Integração do fluxo de demanda; conexão com investidores não comprovada. |
| RUB-05-08 | Validação: demonstração da coerência das recomendações geradas | Comparar entradas conhecidas, resultados esperados, empates e casos extremos. | PARCIAL | [14-gestao-produto-evolucao](../../docs/14-gestao-produto-evolucao/README.md) · CT-05, CT-ML-01; EV-34. Regras testadas; coerência do ML e critérios de investimento requerem teste. |

## CR-06 — Dashboard, indicadores e relatórios (10%)

| ID | Requisito | Aceitação | Estado | Evidência / limite |
| --- | --- | --- | --- | --- | --- |
| RUB-06-01 | Dashboard com informações relevantes para cada perfil | Acessar painel de cada perfil com indicadores autorizados. | PARCIAL | [14-gestao-produto-evolucao](../../docs/14-gestao-produto-evolucao/README.md) · CT-01, CT-04; EV-18, EV-19. Telas e vitrine por perfil; dashboard completo não comprovado. |
| RUB-06-02 | Indicadores de startups e investidores cadastrados | Conferir contagens de ambos os perfis com consulta controlada ao banco. | NAO_COMPROVADO | [14-gestao-produto-evolucao](../../docs/14-gestao-produto-evolucao/README.md) · CT-DASH-01. KPIs definidos; painel com ambas as contagens não comprovado. |
| RUB-06-03 | Quantidade de interesses, matches e conexões realizadas | Conferir contadores com registros de interesse e conexão reais de teste. | NAO_COMPROVADO | [14-gestao-produto-evolucao](../../docs/14-gestao-produto-evolucao/README.md) · CT-DASH-01, CT-MATCH-01. Não comprovado; não usar propostas como substituto. |
| RUB-06-04 | Visualizações gráficas e filtros | Filtrar período/segmento e comparar gráficos com base persistida. | NAO_COMPROVADO | [14-gestao-produto-evolucao](../../docs/14-gestao-produto-evolucao/README.md) · CT-DASH-01. Não demonstrado integralmente. |
| RUB-06-05 | Área administrativa para acompanhamento da plataforma | Administrador autorizado consulta e audita indicadores; usuário comum é bloqueado. | PARCIAL | [14-gestao-produto-evolucao](../../docs/14-gestao-produto-evolucao/README.md) · CT-04, CT-DASH-01. Django Admin identificado; painel analítico específico não comprovado. |

## CR-07 — Canvas, plano de negócio e monetização (10%)

| ID | Requisito | Aceitação | Estado | Evidência / limite |
| --- | --- | --- | --- | --- | --- |
| RUB-07-01 | Business Model Canvas: versão final com os nove blocos | Conferir nove blocos e versão vigente em Markdown e PDF. | ATENDIDO_DOCUMENTAL | [01-visao-estrategia-negocio](../../docs/01-visao-estrategia-negocio/README.md) · DOC-BMC. Artefato incluído; ML e pagamentos conforme equipe. |
| RUB-07-02 | Proposta de valor: benefícios para startups e investidores | Identificar benefícios dos dois públicos e do contratante. | ATENDIDO_DOCUMENTAL | [01-visao-estrategia-negocio](../../docs/01-visao-estrategia-negocio/README.md) · DOC-BMC, DOC-LEAN. Propostas documentadas; adoção ainda hipótese. |
| RUB-07-03 | Público-alvo: segmentos de clientes e necessidades | Distinguir startup, contratante e investidor, inclusive pagador. | ATENDIDO_DOCUMENTAL | [01-visao-estrategia-negocio](../../docs/01-visao-estrategia-negocio/README.md) · DOC-LEAN, DOC-BMC. Segmentação documentada. |
| RUB-07-04 | Modelo de negócio: estratégia de operação e sustentabilidade | Descrever fluxo comercial, receitas, custos e dependências. | ATENDIDO_DOCUMENTAL | [01-visao-estrategia-negocio](../../docs/01-visao-estrategia-negocio/README.md) · DOC-PLANO, DOC-MONET. Estratégia híbrida; sustentabilidade não comprovada. |
| RUB-07-05 | Monetização: definição de planos, assinaturas ou outras receitas | Conferir preços, condições, comissões e repasses; não confundir aporte com equity. | ATENDIDO_DOCUMENTAL | [01-visao-estrategia-negocio](../../docs/01-visao-estrategia-negocio/README.md) · DOC-MONET, DOC-CANVAS-MONET. Modelo definido; transações não homologadas. |
| RUB-07-06 | Custos: identificação das despesas e fontes de receita | Conferir custos e receitas separando repasses e comissões. | ATENDIDO_DOCUMENTAL | [01-visao-estrategia-negocio](../../docs/01-visao-estrategia-negocio/README.md) · DOC-PLANO, DOC-MONET. R$ 1.050/mês estimados; não despesa realizada. |
| RUB-07-07 | Mercado: concorrentes e diferenciais competitivos | Apresentar comparação competitiva e dimensionamento coerente. | ATENDIDO_DOCUMENTAL | [01-visao-estrategia-negocio](../../docs/01-visao-estrategia-negocio/README.md) · DOC-PLANO, DOC-TAM. TAM/SAM/SOM corrigidos; premissas explicitadas. |
| RUB-07-08 | Go-to-Market: estratégia de lançamento e aquisição de usuários | Definir canais, metas, orçamento, fases e KPIs. | ATENDIDO_DOCUMENTAL | [01-visao-estrategia-negocio](../../docs/01-visao-estrategia-negocio/README.md) · DOC-GTM. Estratégia documentada; não campanha realizada. |
| RUB-07-09 | Viabilidade: justificativa do potencial de adoção do produto | Demonstrar proposta, hipóteses e cenários; evidenciar risco financeiro. | ATENDIDO_DOCUMENTAL | [01-visao-estrategia-negocio](../../docs/01-visao-estrategia-negocio/README.md) · DOC-PLANO, DOC-TAM, DOC-GTM. Justificativa documentada; SOM inicial não cobre custos. |

## CR-08 — Governança, LGPD e controle de acesso (10%)

| ID | Requisito | Aceitação | Estado | Evidência / limite |
| --- | --- | --- | --- | --- | --- |
| RUB-08-01 | Autenticação, autorização e controle de permissões | Rejeitar acesso anônimo, de outro papel ou sem titularidade. | ATENDIDO_DOCUMENTAL | [10-seguranca-privacidade-lgpd](../../docs/10-seguranca-privacidade-lgpd/README.md) · CT-01, CT-04, CT-06; EV-34. Controles e testes locais das rotas existentes. |
| RUB-08-02 | Proteção de APIs e informações sensíveis | Validar sessão, CSRF, visibilidade e rejeição de requisições indevidas. | ATENDIDO_DOCUMENTAL | [10-seguranca-privacidade-lgpd](../../docs/10-seguranca-privacidade-lgpd/README.md) · CT-04, CT-06; EV-34. Controles de baseline; não pentest integral. |
| RUB-08-03 | Gestão de consentimento e políticas de utilização | Registrar aceite versionado e verificar política e consentimento de notificações. | ATENDIDO_DOCUMENTAL | [10-seguranca-privacidade-lgpd](../../docs/10-seguranca-privacidade-lgpd/README.md) · CT-04, CT-09; EV-09, EV-30, EV-31. Consentimento documentado; validade jurídica não avaliada. |
| RUB-08-04 | Tratamento dos dados conforme requisitos aplicáveis da LGPD | Mapear finalidade, base legal, direitos, retenção, exclusão e operadores. | PARCIAL | [10-seguranca-privacidade-lgpd](../../docs/10-seguranca-privacidade-lgpd/README.md) · CT-04; EV-32; DOC-LGPD. Exclusão e políticas; bases legais/retencão e conformidade formal exigem revisão. |
| RUB-08-05 | Registro de ações relevantes para auditoria | Verificar eventos de transição, autoria e trilha de ações administrativas. | PARCIAL | [10-seguranca-privacidade-lgpd](../../docs/10-seguranca-privacidade-lgpd/README.md) · CT-02, CT-03; EV-34. Histórico de estado existente; auditoria completa não comprovada. |
| RUB-08-06 | Documentação das políticas de segurança e privacidade | Localizar políticas, responsabilidades e procedimentos de incidentes. | ATENDIDO_DOCUMENTAL | [10-seguranca-privacidade-lgpd](../../docs/10-seguranca-privacidade-lgpd/README.md) · DOC-LGPD; EV-09. Documentação publicada; não certificação de conformidade. |

## CR-09 — Verificação, validação e testes (10%)

| ID | Requisito | Aceitação | Estado | Evidência / limite |
| --- | --- | --- | --- | --- | --- |
| RUB-09-01 | Plano de testes com cenários e resultados esperados | Cada requisito possui cenário, condição, resultado esperado e responsável sugerido. | ATENDIDO_DOCUMENTAL | [11-testes-validacao-homologacao](../../docs/11-testes-validacao-homologacao/README.md) · DOC-VV; CT-RUB. Plano e matriz agora incluídos; não execução dos novos casos. |
| RUB-09-02 | Testes das principais APIs e regras de negócio | Executar suítes e conferir falhas e resultados das regras centrais. | ATENDIDO_DOCUMENTAL | [11-testes-validacao-homologacao](../../docs/11-testes-validacao-homologacao/README.md) · CT-02, CT-03, CT-05, CT-06; EV-34. 257 backend aprovados em 01/12. |
| RUB-09-03 | Testes automatizados de backend e/ou frontend | Conferir relatório e capturas com contagem e zero falhas. | ATENDIDO_DOCUMENTAL | [11-testes-validacao-homologacao](../../docs/11-testes-validacao-homologacao/README.md) · CT-AUTO-01, CT-AUTO-02; EV-34, EV-35. 302/302 locais; não cobertura de código. |
| RUB-09-04 | Validação dos fluxos de cadastro, busca, matchmaking e conexão | Executar jornada integral da rubrica em ambiente autorizado. | PARCIAL | [11-testes-validacao-homologacao](../../docs/11-testes-validacao-homologacao/README.md) · CT-01, CT-05, CT-MATCH-01; EV-34, EV-35. Fluxo demanda/proposta; conexão bilateral não comprovada. |
| RUB-09-05 | Testes com usuários reais ou beta testers | Registrar consentimento, tarefas, observações e feedback anônimo de participantes. | NAO_COMPROVADO | [11-testes-validacao-homologacao](../../docs/11-testes-validacao-homologacao/README.md) · CT-BETA-01. Entrevistas relatadas não equivalem a testes com usuários; evidência insuficiente. |
| RUB-09-06 | Avaliação de usabilidade e aderência às necessidades dos usuários | Medir conclusão de tarefa, dificuldade, erros e satisfação. | PARCIAL | [11-testes-validacao-homologacao](../../docs/11-testes-validacao-homologacao/README.md) · CT-07, CT-BETA-01; EV-33. Verificações exploratórias; avaliação com usuários não comprovada. |
| RUB-09-07 | Registro de falhas, correções e evidências da validação | Identificar defeito, correção, reteste e evidência, preservando histórico. | ATENDIDO_DOCUMENTAL | [11-testes-validacao-homologacao](../../docs/11-testes-validacao-homologacao/README.md) · DOC-VV; EV-34, EV-35. Web Push histórico, falhas locais corrigidas e índice de 37 registros. |

## CR-10 — Cloud, deploy e integração final (5%)

| ID | Requisito | Aceitação | Estado | Evidência / limite |
| --- | --- | --- | --- | --- | --- |
| RUB-10-01 | Frontend, backend e banco de dados publicados em nuvem | Confirmar frontend e API ativos e conexão com banco de produção autorizado. | PARCIAL | [12-devops-infraestrutura](../../docs/12-devops-infraestrutura/README.md) · CT-CLOUD-01. Vercel/Render informados; banco implantado e versão atual não verificados. |
| RUB-10-02 | Integração funcional de ponta a ponta | Percorrer UI → API → banco → UI no deploy atual e registrar IDs sanitizados. | PARCIAL | [12-devops-infraestrutura](../../docs/12-devops-infraestrutura/README.md) · CT-02, CT-CLOUD-01; EV-10 a EV-17. Fluxo histórico e regressão local; reteste de produção necessário. |
| RUB-10-03 | Aplicação disponível para demonstração | Abrir URL e realizar roteiro em versão publicada, sem erros bloqueadores. | PARCIAL | [12-devops-infraestrutura](../../docs/12-devops-infraestrutura/README.md) · CT-CLOUD-01. URL informada; disponibilidade atual não retestada. |
| RUB-10-04 | Repositórios Git atualizados e README documentado | Verificar README, branches, commits do frontend/backend e documentação. | PARCIAL | [12-devops-infraestrutura](../../docs/12-devops-infraestrutura/README.md) · EV-36, EV-37. PR documental anterior integrado; commits locais de código/deploy não confirmados. |
| RUB-10-05 | Demonstração funcional, organização e respeito ao tempo de apresentação | Executar roteiro cronometrado e registrar demonstração da versão final. | PARCIAL | [12-devops-infraestrutura](../../docs/12-devops-infraestrutura/README.md) · DOC-DEMO. Slides e roteiro disponíveis; apresentação final não comprovada. |
