---
document_id: "DOC-PI-05-STARUP-C2A56AD96279"
title: "Plano complementar de casos de teste"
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

# Plano complementar de casos de teste

[← Matriz](matriz-da-rubrica.md) · [CSV detalhado](casos-de-teste.csv) · [Relatório executado](../qualidade/relatorio-de-execucao-dos-testes.md)

Os 60 casos CT-RUB são propostas de aceitação, não somados aos 302 executados. O responsável indicado é uma atribuição sugerida, não assinatura. Registrar ambiente, data, entradas, resultado observado, evidência e defeito.

### CT-RUB-01-01 — RUB-01-01

**Prioridade:** ALTA · **Responsável sugerido:** Backend · **Estado:** PLANEJADO.

- Precondições: Contas de teste dos papéis e base isolada; sessão limpa.
- Procedimento e resultado esperado: Cadastrar cada papel, entrar e sair; rejeitar credenciais inválidas e sessão encerrada.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-01-02 — RUB-01-02

**Prioridade:** ALTA · **Responsável sugerido:** Backend · **Estado:** PLANEJADO.

- Precondições: Contas de teste dos papéis e base isolada; sessão limpa.
- Procedimento e resultado esperado: Consultar e editar campos permitidos por papel; administrador autorizado gerencia perfis.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-01-03 — RUB-01-03

**Prioridade:** ALTA · **Responsável sugerido:** Backend · **Estado:** PLANEJADO.

- Precondições: Contas de teste dos papéis e base isolada; sessão limpa.
- Procedimento e resultado esperado: Persistir e recuperar os quatro campos em perfil de startup.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-01-04 — RUB-01-04

**Prioridade:** ALTA · **Responsável sugerido:** Backend · **Estado:** PLANEJADO.

- Precondições: Contas de teste dos papéis e base isolada; sessão limpa.
- Procedimento e resultado esperado: Investidor registra tese, interesses e faixa; valores persistem após nova sessão.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-01-05 — RUB-01-05

**Prioridade:** ALTA · **Responsável sugerido:** Backend · **Estado:** PLANEJADO.

- Precondições: Contas de teste dos papéis e base isolada; sessão limpa.
- Procedimento e resultado esperado: Salvar dados permitidos, reler após nova sessão e rejeitar alterações proibidas.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-02-01 — RUB-02-01

**Prioridade:** ALTA · **Responsável sugerido:** Backend · **Estado:** PLANEJADO.

- Precondições: Backend local, PostgreSQL isolado, contrato baseline e sessão conforme rota.
- Procedimento e resultado esperado: Executar requisições válidas pela interface e conferir status e contrato.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-02-02 — RUB-02-02

**Prioridade:** ALTA · **Responsável sugerido:** Backend · **Estado:** PLANEJADO.

- Precondições: Backend local, PostgreSQL isolado, contrato baseline e sessão conforme rota.
- Procedimento e resultado esperado: Localizar URL, view, serializer, service, selector e model pertinentes.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-02-03 — RUB-02-03

**Prioridade:** ALTA · **Responsável sugerido:** Backend · **Estado:** PLANEJADO.

- Precondições: Backend local, PostgreSQL isolado, contrato baseline e sessão conforme rota.
- Procedimento e resultado esperado: Conferir PK/FK, unicidade, avaliação válida e transações concorrentes.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-02-04 — RUB-02-04

**Prioridade:** ALTA · **Responsável sugerido:** Backend · **Estado:** PLANEJADO.

- Precondições: Backend local, PostgreSQL isolado, contrato baseline e sessão conforme rota.
- Procedimento e resultado esperado: Calcular ranking e criar conexão autorizada entre startup e investidor.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-02-05 — RUB-02-05

**Prioridade:** ALTA · **Responsável sugerido:** Backend · **Estado:** PLANEJADO.

- Precondições: Backend local, PostgreSQL isolado, contrato baseline e sessão conforme rota.
- Procedimento e resultado esperado: Rejeitar acesso anônimo, payload inválido e operação de terceiro.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-03-01 — RUB-03-01

**Prioridade:** MEDIA · **Responsável sugerido:** Frontend / UX/UI · **Estado:** PLANEJADO.

- Precondições: Browser de teste desktop/móvel, frontend e API autorizada.
- Procedimento e resultado esperado: Executar fluxo principal em desktop e móvel sem perda de função.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-03-02 — RUB-03-02

**Prioridade:** MEDIA · **Responsável sugerido:** Frontend / UX/UI · **Estado:** PLANEJADO.

- Precondições: Browser de teste desktop/móvel, frontend e API autorizada.
- Procedimento e resultado esperado: Navegar pelos fluxos; reutilizar funções e elementos sem estado inconsistente.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-03-03 — RUB-03-03

**Prioridade:** MEDIA · **Responsável sugerido:** Frontend / UX/UI · **Estado:** PLANEJADO.

- Precondições: Browser de teste desktop/móvel, frontend e API autorizada.
- Procedimento e resultado esperado: Cada papel acessa sua interface; operações administrativas restritas.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-03-04 — RUB-03-04

**Prioridade:** MEDIA · **Responsável sugerido:** Frontend / UX/UI · **Estado:** PLANEJADO.

- Precondições: Browser de teste desktop/móvel, frontend e API autorizada.
- Procedimento e resultado esperado: Verificar estado, atualização de telas e eventos; justificar escolhas da stack.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-03-05 — RUB-03-05

**Prioridade:** MEDIA · **Responsável sugerido:** Frontend / UX/UI · **Estado:** PLANEJADO.

- Precondições: Browser de teste desktop/móvel, frontend e API autorizada.
- Procedimento e resultado esperado: Chamar API, tratar JSON/erros e refletir estado no frontend.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-03-06 — RUB-03-06

**Prioridade:** MEDIA · **Responsável sugerido:** Frontend / UX/UI · **Estado:** PLANEJADO.

- Precondições: Browser de teste desktop/móvel, frontend e API autorizada.
- Procedimento e resultado esperado: Verificar mensagens, teclado, contraste, foco e leitor de tela com tarefas.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-04-01 — RUB-04-01

**Prioridade:** MEDIA · **Responsável sugerido:** Frontend / Backend · **Estado:** PLANEJADO.

- Precondições: Base com registros públicos/privados e dados de teste.
- Procedimento e resultado esperado: Buscar ambos os perfis com autorização e respeitar privacidade.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-04-02 — RUB-04-02

**Prioridade:** MEDIA · **Responsável sugerido:** Frontend / Backend · **Estado:** PLANEJADO.

- Precondições: Base com registros públicos/privados e dados de teste.
- Procedimento e resultado esperado: Combinar quatro filtros e verificar resultados persistidos, inclusive vazios.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-04-03 — RUB-04-03

**Prioridade:** MEDIA · **Responsável sugerido:** Frontend / Backend · **Estado:** PLANEJADO.

- Precondições: Base com registros públicos/privados e dados de teste.
- Procedimento e resultado esperado: Abrir lista e detalhes permitidos; ocultar registros privados.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-04-04 — RUB-04-04

**Prioridade:** MEDIA · **Responsável sugerido:** Frontend / Backend · **Estado:** PLANEJADO.

- Precondições: Base com registros públicos/privados e dados de teste.
- Procedimento e resultado esperado: Criar/alterar oportunidade e conferir atualização após consulta ao banco/API.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-05-01 — RUB-05-01

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Perfis e demandas de teste com fatores conhecidos; investidor autorizado.
- Procedimento e resultado esperado: Comparar perfis controlados variando cada um dos cinco fatores.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-05-02 — RUB-05-02

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Perfis e demandas de teste com fatores conhecidos; investidor autorizado.
- Procedimento e resultado esperado: Calcular score esperado para entradas controladas e comparar com API.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-05-03 — RUB-05-03

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Perfis e demandas de teste com fatores conhecidos; investidor autorizado.
- Procedimento e resultado esperado: Verificar ordem decrescente, desempate e exclusão de demandas já propostas.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-05-04 — RUB-05-04

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Perfis e demandas de teste com fatores conhecidos; investidor autorizado.
- Procedimento e resultado esperado: Registrar interesse autorizado, persistir e impedir duplicidade indevida.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-05-05 — RUB-05-05

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Perfis e demandas de teste com fatores conhecidos; investidor autorizado.
- Procedimento e resultado esperado: Gerar match bilateral conforme regra de consentimento; impedir conexão indevida.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-05-06 — RUB-05-06

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Perfis e demandas de teste com fatores conhecidos; investidor autorizado.
- Procedimento e resultado esperado: Consultar histórico e estados de interesses e conexões de cada parte.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-05-07 — RUB-05-07

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Perfis e demandas de teste com fatores conhecidos; investidor autorizado.
- Procedimento e resultado esperado: Executar fluxo de recomendação e conexão e conferir persistência nos três níveis.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-05-08 — RUB-05-08

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Perfis e demandas de teste com fatores conhecidos; investidor autorizado.
- Procedimento e resultado esperado: Comparar entradas conhecidas, resultados esperados, empates e casos extremos.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-06-01 — RUB-06-01

**Prioridade:** MEDIA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Base controlada com contadores conhecidos; administrador e usuário comum.
- Procedimento e resultado esperado: Acessar painel de cada perfil com indicadores autorizados.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-06-02 — RUB-06-02

**Prioridade:** MEDIA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Base controlada com contadores conhecidos; administrador e usuário comum.
- Procedimento e resultado esperado: Conferir contagens de ambos os perfis com consulta controlada ao banco.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-06-03 — RUB-06-03

**Prioridade:** MEDIA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Base controlada com contadores conhecidos; administrador e usuário comum.
- Procedimento e resultado esperado: Conferir contadores com registros de interesse e conexão reais de teste.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-06-04 — RUB-06-04

**Prioridade:** MEDIA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Base controlada com contadores conhecidos; administrador e usuário comum.
- Procedimento e resultado esperado: Filtrar período/segmento e comparar gráficos com base persistida.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-06-05 — RUB-06-05

**Prioridade:** MEDIA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Base controlada com contadores conhecidos; administrador e usuário comum.
- Procedimento e resultado esperado: Administrador autorizado consulta e audita indicadores; usuário comum é bloqueado.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-07-01 — RUB-07-01

**Prioridade:** MEDIA · **Responsável sugerido:** Documentação / equipe · **Estado:** PLANEJADO.

- Precondições: Artefatos vigentes em Markdown/PDF/Word e premissas financeiras.
- Procedimento e resultado esperado: Conferir nove blocos e versão vigente em Markdown e PDF.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-07-02 — RUB-07-02

**Prioridade:** MEDIA · **Responsável sugerido:** Documentação / equipe · **Estado:** PLANEJADO.

- Precondições: Artefatos vigentes em Markdown/PDF/Word e premissas financeiras.
- Procedimento e resultado esperado: Identificar benefícios dos dois públicos e do contratante.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-07-03 — RUB-07-03

**Prioridade:** MEDIA · **Responsável sugerido:** Documentação / equipe · **Estado:** PLANEJADO.

- Precondições: Artefatos vigentes em Markdown/PDF/Word e premissas financeiras.
- Procedimento e resultado esperado: Distinguir startup, contratante e investidor, inclusive pagador.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-07-04 — RUB-07-04

**Prioridade:** MEDIA · **Responsável sugerido:** Documentação / equipe · **Estado:** PLANEJADO.

- Precondições: Artefatos vigentes em Markdown/PDF/Word e premissas financeiras.
- Procedimento e resultado esperado: Descrever fluxo comercial, receitas, custos e dependências.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-07-05 — RUB-07-05

**Prioridade:** MEDIA · **Responsável sugerido:** Documentação / equipe · **Estado:** PLANEJADO.

- Precondições: Artefatos vigentes em Markdown/PDF/Word e premissas financeiras.
- Procedimento e resultado esperado: Conferir preços, condições, comissões e repasses; não confundir aporte com equity.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-07-06 — RUB-07-06

**Prioridade:** MEDIA · **Responsável sugerido:** Documentação / equipe · **Estado:** PLANEJADO.

- Precondições: Artefatos vigentes em Markdown/PDF/Word e premissas financeiras.
- Procedimento e resultado esperado: Conferir custos e receitas separando repasses e comissões.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-07-07 — RUB-07-07

**Prioridade:** MEDIA · **Responsável sugerido:** Documentação / equipe · **Estado:** PLANEJADO.

- Precondições: Artefatos vigentes em Markdown/PDF/Word e premissas financeiras.
- Procedimento e resultado esperado: Apresentar comparação competitiva e dimensionamento coerente.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-07-08 — RUB-07-08

**Prioridade:** MEDIA · **Responsável sugerido:** Documentação / equipe · **Estado:** PLANEJADO.

- Precondições: Artefatos vigentes em Markdown/PDF/Word e premissas financeiras.
- Procedimento e resultado esperado: Definir canais, metas, orçamento, fases e KPIs.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-07-09 — RUB-07-09

**Prioridade:** MEDIA · **Responsável sugerido:** Documentação / equipe · **Estado:** PLANEJADO.

- Precondições: Artefatos vigentes em Markdown/PDF/Word e premissas financeiras.
- Procedimento e resultado esperado: Demonstrar proposta, hipóteses e cenários; evidenciar risco financeiro.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-08-01 — RUB-08-01

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Ambiente isolado, papéis distintos, registros públicos/privados e consentimento.
- Procedimento e resultado esperado: Rejeitar acesso anônimo, de outro papel ou sem titularidade.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-08-02 — RUB-08-02

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Ambiente isolado, papéis distintos, registros públicos/privados e consentimento.
- Procedimento e resultado esperado: Validar sessão, CSRF, visibilidade e rejeição de requisições indevidas.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-08-03 — RUB-08-03

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Ambiente isolado, papéis distintos, registros públicos/privados e consentimento.
- Procedimento e resultado esperado: Registrar aceite versionado e verificar política e consentimento de notificações.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-08-04 — RUB-08-04

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Ambiente isolado, papéis distintos, registros públicos/privados e consentimento.
- Procedimento e resultado esperado: Mapear finalidade, base legal, direitos, retenção, exclusão e operadores.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-08-05 — RUB-08-05

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Ambiente isolado, papéis distintos, registros públicos/privados e consentimento.
- Procedimento e resultado esperado: Verificar eventos de transição, autoria e trilha de ações administrativas.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-08-06 — RUB-08-06

**Prioridade:** ALTA · **Responsável sugerido:** CTO / Backend · **Estado:** PLANEJADO.

- Precondições: Ambiente isolado, papéis distintos, registros públicos/privados e consentimento.
- Procedimento e resultado esperado: Localizar políticas, responsabilidades e procedimentos de incidentes.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-09-01 — RUB-09-01

**Prioridade:** ALTA · **Responsável sugerido:** Equipe / Documentação · **Estado:** PLANEJADO.

- Precondições: Suítes, relatório e participantes consentidos quando aplicável.
- Procedimento e resultado esperado: Cada requisito possui cenário, condição, resultado esperado e responsável sugerido.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-09-02 — RUB-09-02

**Prioridade:** ALTA · **Responsável sugerido:** Equipe / Documentação · **Estado:** PLANEJADO.

- Precondições: Suítes, relatório e participantes consentidos quando aplicável.
- Procedimento e resultado esperado: Executar suítes e conferir falhas e resultados das regras centrais.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-09-03 — RUB-09-03

**Prioridade:** ALTA · **Responsável sugerido:** Equipe / Documentação · **Estado:** PLANEJADO.

- Precondições: Suítes, relatório e participantes consentidos quando aplicável.
- Procedimento e resultado esperado: Conferir relatório e capturas com contagem e zero falhas.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-09-04 — RUB-09-04

**Prioridade:** ALTA · **Responsável sugerido:** Equipe / Documentação · **Estado:** PLANEJADO.

- Precondições: Suítes, relatório e participantes consentidos quando aplicável.
- Procedimento e resultado esperado: Executar jornada integral da rubrica em ambiente autorizado.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-09-05 — RUB-09-05

**Prioridade:** ALTA · **Responsável sugerido:** Equipe / Documentação · **Estado:** PLANEJADO.

- Precondições: Suítes, relatório e participantes consentidos quando aplicável.
- Procedimento e resultado esperado: Registrar consentimento, tarefas, observações e feedback anônimo de participantes.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-09-06 — RUB-09-06

**Prioridade:** ALTA · **Responsável sugerido:** Equipe / Documentação · **Estado:** PLANEJADO.

- Precondições: Suítes, relatório e participantes consentidos quando aplicável.
- Procedimento e resultado esperado: Medir conclusão de tarefa, dificuldade, erros e satisfação.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-09-07 — RUB-09-07

**Prioridade:** ALTA · **Responsável sugerido:** Equipe / Documentação · **Estado:** PLANEJADO.

- Precondições: Suítes, relatório e participantes consentidos quando aplicável.
- Procedimento e resultado esperado: Identificar defeito, correção, reteste e evidência, preservando histórico.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-10-01 — RUB-10-01

**Prioridade:** ALTA · **Responsável sugerido:** CTO / equipe · **Estado:** PLANEJADO.

- Precondições: Deploy autorizado, contas descartáveis e roteiro; sem cobrança real.
- Procedimento e resultado esperado: Confirmar frontend e API ativos e conexão com banco de produção autorizado.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-10-02 — RUB-10-02

**Prioridade:** ALTA · **Responsável sugerido:** CTO / equipe · **Estado:** PLANEJADO.

- Precondições: Deploy autorizado, contas descartáveis e roteiro; sem cobrança real.
- Procedimento e resultado esperado: Percorrer UI → API → banco → UI no deploy atual e registrar IDs sanitizados.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-10-03 — RUB-10-03

**Prioridade:** ALTA · **Responsável sugerido:** CTO / equipe · **Estado:** PLANEJADO.

- Precondições: Deploy autorizado, contas descartáveis e roteiro; sem cobrança real.
- Procedimento e resultado esperado: Abrir URL e realizar roteiro em versão publicada, sem erros bloqueadores.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-10-04 — RUB-10-04

**Prioridade:** ALTA · **Responsável sugerido:** CTO / equipe · **Estado:** PLANEJADO.

- Precondições: Deploy autorizado, contas descartáveis e roteiro; sem cobrança real.
- Procedimento e resultado esperado: Verificar README, branches, commits do frontend/backend e documentação.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.

### CT-RUB-10-05 — RUB-10-05

**Prioridade:** ALTA · **Responsável sugerido:** CTO / equipe · **Estado:** PLANEJADO.

- Precondições: Deploy autorizado, contas descartáveis e roteiro; sem cobrança real.
- Procedimento e resultado esperado: Executar roteiro cronometrado e registrar demonstração da versão final.
- Evidência requerida: Registro datado do ambiente, entradas, resultado observado e referência de log/captura sanitizada.
- Resultado observado: não executado como caso novo.
