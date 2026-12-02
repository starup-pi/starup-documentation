---
document_id: "DOC-PI-05-STARUP-EE0CD4CC6630"
title: "Módulo 02 — Gestão do projeto"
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

# Módulo 02 — Gestão do projeto

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 02 — Gestão do projeto

> Fonte interna: `documentacao/edicao_2.0/02_Gestao_do_Projeto/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-02-001 |
| Versão / data | 2.0 / 17/11/2026 |
| Autor | Equipe StarUP |
| Responsáveis pela conferência | Marlio Ramos: documentação; João Pedro, Victor Torres e Luis Augusto: partes técnicas; professores: avaliação acadêmica conforme atribuição |
| Aprovação formal | Não registrada para esta versão |
| Status | AGUARDANDO VALIDAÇÃO |
| Público | Equipe StarUP, orientadores e mantenedores |

##### Termos técnicos deste módulo

As explicações abaixo ajudam a acompanhar a leitura. Nomes de arquivos, comandos e campos do sistema foram mantidos como aparecem no código.

| Termo | Explicação simples |
|---|---|
| baseline | Versão de referência usada na análise. |
| homologação | Verificação feita pelos responsáveis para confirmar que o sistema atende ao esperado. |
| RACI | Quadro que indica quem executa, aprova, é consultado e recebe informação. |
| ADR | Registro de uma decisão importante sobre a organização técnica do sistema. |
| PO | Responsável por orientar as prioridades e o valor do produto. |
| QA | Atividades de verificação da qualidade do software. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Reunimos aqui o planejamento do projeto, os critérios de entrega e as responsabilidades que precisamos formalizar.

Organizar execução, entregas e decisões sem inventar cronograma histórico ou funções da equipe.

##### Termo de abertura — minuta

Produto: StarUP. Objetivo: demonstrar o fluxo completo demanda–avaliação e sustentar continuidade técnica. Professores informados: Geraldo Gomes e Andre Silva. Funções da equipe registradas no módulo 16. Patrocinador, atribuição específica de orientação, gestão operacional, datas, orçamento e aceite ainda não confirmados. Escopo da baseline: funcionalidades identificadas nos módulos 03 e 09.

##### EAP proposta

1. Diagnóstico e baseline; 2. requisitos e processos; 3. arquitetura e dados; 4. implementação/integracão; 5. testes e homologação; 6. implantação e operação; 7. documentação e entrega acadêmica.

##### Marcos com datas a definir

M1: versão de referência validada. M2: requisitos priorizados. M3: instalação reproduzida. M4: fluxo principal homologado. M5: riscos críticos tratados. M6: entrega aceita. Datas dependem de responsáveis e prazo acadêmico.

##### Comunicação e mudanças

Proposta: reunião semanal curta, impedimentos em issues e decisões técnicas em ADR. Mudança deve registrar motivo, requisitos, código, dados, APIs, segurança, testes, manuais e necessidade de nova homologação. PRs e reuniões reais não foram verificados.

##### RACI preliminar

PO valida escopo e critérios; desenvolvimento responde por código e revisão técnica; QA executa cenários; operação valida deploy/recuperação; orientador valida exigências acadêmicas. As funções dos seis integrantes estão registradas. Responsabilidades de operação e decisões formais de aceite continuam distintas dessas funções; a matriz por processos deve explicitar essas atribuições.

##### Encerramento

Entregar commits, artefatos, pendências aceitas, instruções de instalação e manutenção; realizar transferência de conhecimento e registrar aceite do módulo 11.

##### Fontes, evidências e dependências

Consultar o catálogo de evidências no módulo 00. Dependências: requisitos (03), código nos commits registrados e validação pelos responsáveis.

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 17/11/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

#### 02 — Gestao do Projeto: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/02_Gestao_do_Projeto/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 17/11/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Como transformamos o objetivo em trabalho

Gerenciar o projeto significa organizar o que será entregue, em qual ordem e com quais responsáveis. O primeiro passo é definir o MVP: a parte essencial que precisa funcionar para demonstrar a proposta do StarUP. Uma atividade só deve ser considerada terminada quando atender ao critério combinado e tiver evidência suficiente.

##### Estrutura de trabalho proposta

| Etapa | Atividades principais | Resultado esperado |
|---|---|---|
| Entendimento | Confirmar problema, públicos, limites e critérios acadêmicos | Escopo compreensível pela equipe. |
| Requisitos | Descrever funções, regras e critérios de aceitação | Lista verificável do que o produto deve fazer. |
| Engenharia | Organizar interface, servidor, dados e integrações | Solução técnica ligada aos requisitos. |
| Qualidade | Executar testes e registrar resultados | Conhecimento dos comportamentos corretos e das falhas. |
| Entrega | Preparar ambiente, manuais e apresentação | Versão reproduzível e material de continuidade. |

Essa organização é uma proposta de planejamento. Ela não deve ser confundida com o histórico de tarefas realmente executadas pela equipe.

##### Como escrever uma tarefa útil

Uma tarefa precisa indicar a ação, o resultado e o modo de verificar. “Fazer o login” é vago. Uma descrição melhor é “validar que uma conta Cliente entra, permanece conectada após recarregar e sai sem manter dados privados na interface”. O responsável consegue executar e o revisor sabe o que conferir.

Para cada tarefa, registrar: identificador, descrição, responsável, prioridade, dependências, prazo definido pela equipe e critério de conclusão. Caso a tarefa dependa de acesso ou decisão, indicar qual é o bloqueio e quem pode removê-lo.

##### Responsabilidades sem atribuições inventadas

A equipe possui seis integrantes cadastrados no módulo 16, mas as funções individuais estão registradas no módulo 16. A matriz RACI pode organizar quem executa, quem aprova, quem é consultado e quem recebe informação. Não devemos associar liderança, QA ou desenvolvimento a uma pessoa apenas pela quantidade de commits.

##### Mudança de escopo

Antes de incluir uma função nova, avaliamos o efeito sobre interface, dados, permissões, API, testes e documentação. Um chat, por exemplo, exige muito mais do que uma tela: envolve armazenamento de mensagens, acesso, notificações e privacidade. Por isso, o impacto deve ser discutido antes de assumir a entrega.

##### Riscos e impedimentos

Risco é algo que pode acontecer, como atraso por dependência de hospedagem. Impedimento é algo que já bloqueia uma atividade, como não ter conta de teste. Para tratar ambos, registramos efeito, prioridade, ação e responsável. Uma pendência sem responsável tende a permanecer aberta mesmo quando sua solução é simples.

##### Encerramento de uma etapa

Conferir o que foi combinado, verificar evidências, registrar limitações e transferir o conhecimento. No encerramento do projeto acadêmico, precisamos também confirmar os arquivos exigidos pelo Senac, o prazo, o orientador e o formato da apresentação. Esses dados precisam vir das regras reais da atividade.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

Material operacional adicional: ORGANIZACAO DO TRABALHO (`ORGANIZACAO_DO_TRABALHO.md`).

##### Atualização de responsabilidades

João Pedro coordena a operação; Luís Augusto cuida do backend e do banco; Victor Torres cuida do frontend. Divisão operacional registrada no projeto. Contatos, acessos, substitutos e prazos não foram fornecidos. Consulte o registro de responsabilidades (`../16_Equipe_de_Desenvolvimento_e_GitHub/CONFIRMACAO_DE_RESPONSABILIDADES.md`). Esta atribuição não comprova execução ou aprovação de testes.

#### Organização do trabalho — proposta pronta para revisão

> Fonte interna: `documentacao/edicao_2.0/02_Gestao_do_Projeto/ORGANIZACAO_DO_TRABALHO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


Equipe StarUP · 2.0 · 17/11/2026

##### Critério

Esta proposta organiza o trabalho por responsabilidade, sem atribuir cargos não confirmados aos integrantes. Pode ser aplicada assim que os responsáveis forem designados. Não exige que a equipe escreva o plano novamente.

| Frente | Atividade | Entrega verificável | Quem deve confirmar o resultado |
|---|---|---|---|
| Produto | Confirmar escopo do fluxo demanda–avaliação | Lista de funções essenciais aceita | Responsável pelo produto |
| Backend | Conferir regras, permissão e integridade | Testes e contratos consistentes com o código | Responsável técnico |
| Frontend | Conferir interação e estados | Roteiros de navegação com resultados | Revisor da interface |
| Dados | Executar migrações e recuperação em ambiente isolado | Log de execução e conferência | Responsável pelo ambiente |
| Qualidade | Executar os casos de teste | Resultado observado e evidência por cenário | Responsável pela validação |
| Documentação | Manter conteúdo, fontes, versões e linguagem | 17 módulos com conteúdo e links coerentes | Revisor documental |
| Academia | Conferir rubrica e formato de apresentação | Entrega compatível com a atividade | Orientador ou responsável acadêmico |

##### Ordem de execução

1. Fixar versão e ambiente.
2. Confirmar os cenários essenciais já descritos.
3. Executar testes independentes e registrar bloqueios de acesso.
4. Testar o fluxo completo com contas dedicadas.
5. Corrigir falhas identificadas conforme autorização.
6. Repetir testes afetados.
7. Atualizar manuais, riscos e evidências.
8. Conferir entrega acadêmica e registrar aceite do conteúdo efetivamente revisado.

##### Definição de pronto proposta

A função está descrita, ligada ao código, testada no cenário exigido e sem falha crítica conhecida não tratada. Os limites são compreendidos e o responsável aceita o resultado. Para documentos, não é necessário fingir conclusão de testes: é necessário descrever com precisão a situação real.

##### Reunião de confirmação

Perguntas objetivas: quem responde por cada frente; qual é a data real de entrega; quais funções pertencem ao MVP; qual ambiente pode receber testes. Registrar a resposta e atualizar apenas os campos correspondentes. Não reabrir discussões técnicas já documentadas sem motivo concreto.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-02)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-02)
